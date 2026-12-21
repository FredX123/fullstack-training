import java.util.Random;
import java.util.Scanner;

public class GuessingGame {
    public static void main(String[] args) {
        Random random = new Random(42);
        int secret = random.nextInt(1, 11);
        try (Scanner input = new Scanner(System.in)) {
            System.out.println("Guess a number from 1 to 10:");
            int attempts = 0;
            boolean won = false;
            while (attempts < 3 && !won && input.hasNextInt()) {
                int guess = input.nextInt();
                if (guess < 1 || guess > 10) {
                    System.out.println("Outside range");
                    continue;
                }
                attempts++;
                if (guess == secret) {
                    won = true;
                } else {
                    System.out.println(guess < secret ? "Higher" : "Lower");
                }
            }
            if (won) {
                System.out.println("Correct after " + attempts + " attempts");
            } else {
                System.out.println("Round ended; secret was " + secret);
            }
        }
    }
}
