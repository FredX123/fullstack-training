import java.util.Scanner;

public class TokenAndLine {
    public static void main(String[] args) {
        try (Scanner input = new Scanner(System.in)) {
            System.out.println("Age:");
            int age = input.nextInt();
            input.nextLine(); // Consume the remainder of the age line.
            System.out.println("Full name:");
            String name = input.nextLine();
            System.out.println(name + " is " + age + ".");
        }
    }
}
