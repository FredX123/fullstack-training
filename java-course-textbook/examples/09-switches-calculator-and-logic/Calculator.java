import java.util.Locale;
import java.util.Scanner;

public class Calculator {
    public static void main(String[] args) {
        try (Scanner input = new Scanner(System.in).useLocale(Locale.ROOT)) {
            System.out.println("Left number, operator, right number:");
            double left = input.nextDouble();
            String operator = input.next();
            double right = input.nextDouble();
            if (!Double.isFinite(left) || !Double.isFinite(right)) {
                System.out.println("Use finite operands");
                return;
            }
            if (operator.equals("/") && right == 0) {
                System.out.println("Cannot divide by zero");
                return;
            }
            double result;
            switch (operator) {
                case "+" -> result = left + right;
                case "-" -> result = left - right;
                case "*" -> result = left * right;
                case "/" -> result = left / right;
                default -> {
                    System.out.println("Unknown operator");
                    return;
                }
            }
            System.out.printf(Locale.ROOT, "Result: %.2f%n", result);
        }
    }
}
