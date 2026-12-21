import java.util.Random;
import java.util.Scanner;

public class DiceReport {
    static int roll(Random random) {
        return random.nextInt(1, 7);
    }

    static String picture(int face) {
        return switch (face) {
            case 1 -> "[ . ]";
            case 2 -> "[ : ]";
            case 3 -> "[: .]";
            case 4 -> "[:: ]";
            case 5 -> "[::.]";
            case 6 -> "[:::]";
            default -> "[ ? ]";
        };
    }

    public static void main(String[] args) {
        try (Scanner input = new Scanner(System.in)) {
            System.out.println("Number of dice (1..20):");
            int count = input.nextInt();
            if (count < 1 || count > 20) {
                System.out.println("Invalid dice count");
                return;
            }
            Random random = new Random(42);
            int total = 0;
            for (int i = 0; i < count; i++) {
                int face = roll(random);
                total += face;
                System.out.println(face + " " + picture(face));
            }
            System.out.println("Total: " + total);
        }
    }
}
