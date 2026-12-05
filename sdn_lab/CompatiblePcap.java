import cic.cs.unb.ca.jnetpcap.BasicPacketInfo;
import cic.cs.unb.ca.jnetpcap.FlowFeature;
import cic.cs.unb.ca.jnetpcap.FlowGenerator;
import cic.cs.unb.ca.jnetpcap.IdGenerator;
import java.io.BufferedInputStream;
import java.io.BufferedWriter;
import java.io.DataInputStream;
import java.io.EOFException;
import java.io.IOException;
import java.nio.ByteBuffer;
import java.nio.ByteOrder;
import java.nio.file.Files;
import java.nio.file.Path;
import java.nio.file.Paths;
import java.nio.file.StandardOpenOption;
import java.util.Arrays;

/** Decode full Ethernet/IPv4 TCP and UDP PCAPs without loading native jNetPcap.
 *  Flow lifecycle and every feature calculation come from the original JAR.
 */
public final class CompatiblePcap {
    private static final IdGenerator IDS = new IdGenerator();

    private static int unsigned16(byte[] data, int offset) {
        return ((data[offset] & 255) << 8) | (data[offset + 1] & 255);
    }

    private static BasicPacketInfo decode(byte[] data, long timestamp) throws IOException {
        if (data.length < 14) {
            throw new IOException("Truncated Ethernet header");
        }
        int network = 14;
        int type = unsigned16(data, 12);
        while (type == 0x8100 || type == 0x88a8) {
            if (data.length < network + 4) {
                throw new IOException("Truncated VLAN header");
            }
            type = unsigned16(data, network + 2);
            network += 4;
        }
        if (type != 0x0800) {
            return null;
        }
        if (data.length < network + 20 || (data[network] >>> 4 & 15) != 4) {
            throw new IOException("Invalid IPv4 header");
        }
        int ipHeader = (data[network] & 15) * 4;
        int ipLength = unsigned16(data, network + 2);
        if (ipHeader < 20 || ipLength < ipHeader || data.length < network + ipLength) {
            throw new IOException("Truncated or invalid IPv4 packet");
        }
        if ((unsigned16(data, network + 6) & 0x3fff) != 0) {
            throw new IOException("Fragmented IPv4 packets require separate compatibility validation");
        }
        int protocol = data[network + 9] & 255;
        if (protocol != 6 && protocol != 17) {
            return null;
        }
        int transport = network + ipHeader;
        int transportLength = ipLength - ipHeader;
        int header = protocol == 6 ? 20 : 8;
        if (transportLength < header) {
            throw new IOException("Truncated transport header");
        }
        if (protocol == 6) {
            header = ((data[transport + 12] >>> 4) & 15) * 4;
        }
        if (header < (protocol == 6 ? 20 : 8) || transportLength < header) {
            throw new IOException("Invalid transport header length");
        }
        BasicPacketInfo packet = new BasicPacketInfo(IDS);
        packet.setSrc(Arrays.copyOfRange(data, network + 12, network + 16));
        packet.setDst(Arrays.copyOfRange(data, network + 16, network + 20));
        packet.setSrcPort(unsigned16(data, transport));
        packet.setDstPort(unsigned16(data, transport + 2));
        packet.setProtocol(protocol);
        packet.setTimeStamp(timestamp);
        packet.setHeaderBytes(header);
        packet.setPayloadBytes(transportLength - header);
        if (protocol == 6) {
            int flags = data[transport + 13] & 255;
            packet.setTCPWindow(unsigned16(data, transport + 14));
            packet.setFlagFIN((flags & 1) != 0);
            packet.setFlagSYN((flags & 2) != 0);
            packet.setFlagRST((flags & 4) != 0);
            packet.setFlagPSH((flags & 8) != 0);
            packet.setFlagACK((flags & 16) != 0);
            packet.setFlagURG((flags & 32) != 0);
            packet.setFlagECE((flags & 64) != 0);
            packet.setFlagCWR((flags & 128) != 0);
        }
        return packet;
    }

    public static void main(String[] args) throws Exception {
        if (args.length != 2) {
            throw new IllegalArgumentException("Usage: CompatiblePcap input.pcap output.csv");
        }
        Path input = Paths.get(args[0]);
        Path output = Paths.get(args[1]);
        FlowGenerator generator = new FlowGenerator(true, 120000000L, 5000000L);
        long total = 0;
        long accepted = 0;
        try (DataInputStream source = new DataInputStream(new BufferedInputStream(Files.newInputStream(input)));
             BufferedWriter target = Files.newBufferedWriter(output, StandardOpenOption.CREATE_NEW)) {
            byte[] global = new byte[24];
            source.readFully(global);
            int magic = ByteBuffer.wrap(global).getInt();
            boolean nano = magic == 0x4d3cb2a1 || magic == 0xa1b23c4d;
            ByteOrder order;
            if (magic == 0xd4c3b2a1 || magic == 0x4d3cb2a1) {
                order = ByteOrder.LITTLE_ENDIAN;
            } else if (magic == 0xa1b2c3d4 || magic == 0xa1b23c4d) {
                order = ByteOrder.BIG_ENDIAN;
            } else {
                throw new IOException("Expected classic PCAP");
            }
            if (ByteBuffer.wrap(global).order(order).getInt(20) != 1) {
                throw new IOException("Expected Ethernet link type");
            }
            target.write(FlowFeature.getHeader());
            target.newLine();
            generator.addFlowListener(flow -> {
                try {
                    target.write(flow.dumpFlowBasedFeaturesEx());
                    target.newLine();
                } catch (IOException error) {
                    throw new java.io.UncheckedIOException(error);
                }
            });
            while (true) {
                int first = source.read();
                if (first == -1) {
                    break;
                }
                byte[] record = new byte[16];
                record[0] = (byte) first;
                source.readFully(record, 1, 15);
                ByteBuffer fields = ByteBuffer.wrap(record).order(order);
                long seconds = Integer.toUnsignedLong(fields.getInt());
                long fraction = Integer.toUnsignedLong(fields.getInt());
                int length = fields.getInt();
                int originalLength = fields.getInt();
                if (length < 0 || length > 16777216 || originalLength != length) {
                    throw new IOException("Truncated or invalid captured packet");
                }
                byte[] data = new byte[length];
                source.readFully(data);
                BasicPacketInfo packet = decode(data, seconds * 1000000L + (nano ? fraction / 1000L : fraction));
                total++;
                if (packet != null) {
                    generator.addPacket(packet);
                    accepted++;
                }
            }
            target.flush();
        }
        generator.dumpLabeledCurrentFlow(output.toString(), FlowFeature.getHeader());
        System.err.println("packets=" + total + " accepted=" + accepted);
    }
}
