import java.util.Random;
import java.util.Scanner;

public class AdmissionDraw {
    public static void main(String[] args) {
        try (Scanner input = new Scanner(System.in)) {
            System.out.println("Age:");
            int age = input.nextInt();
            if (age < 0) {
                System.out.println("Invalid age");
            } else if (age < 12) {
                System.out.println("Child admission");
            } else if (age >= 65) {
                System.out.println("Senior admission");
            } else {
                System.out.println("Standard admission");
            }
            Random random = new Random(42); // Repeatable teaching demonstration.
            int ticket = random.nextInt(1, 7);
            System.out.println("Draw: " + ticket);
        }
    }
}
