import java.io.BufferedReader;
import java.io.FileReader;
import java.io.FileWriter;
import java.io.IOException;
import java.nio.charset.StandardCharsets;
import java.nio.file.Path;
import java.util.Scanner;

public class TextFiles {
    public static void main(String[] args) throws IOException {
        try (Scanner input = new Scanner(System.in)) {
            System.out.println("Capacity:");
            try {
                int capacity = Integer.parseInt(input.nextLine());
                System.out.println("Read: " + capacity);
            } catch (NumberFormatException error) {
                System.out.println("Capacity must be an integer");
            }
        }
        Path path = Path.of("exhibits.txt");
        try (FileWriter writer = new FileWriter(path.toFile(), StandardCharsets.UTF_8)) {
            writer.write("Prisms\nEchoes\n");
        }
        try (BufferedReader reader = new BufferedReader(
                new FileReader(path.toFile(), StandardCharsets.UTF_8))) {
            String line;
            while ((line = reader.readLine()) != null) {
                System.out.println("Exhibit: " + line);
            }
        }
    }
}
