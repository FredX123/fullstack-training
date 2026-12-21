import java.util.Locale;
import java.util.Scanner;

public class GrowthReport {
    public static void main(String[] args) {
        try (Scanner input = new Scanner(System.in).useLocale(Locale.ROOT)) {
            System.out.println("Principal, annual percent, compounds/year, years:");
            double principal = input.nextDouble();
            double annualPercent = input.nextDouble();
            int compoundsPerYear = input.nextInt();
            double years = input.nextDouble();
            if (!Double.isFinite(principal) || !Double.isFinite(annualPercent)
                    || !Double.isFinite(years) || principal < 0 || annualPercent < 0
                    || compoundsPerYear <= 0 || years < 0) {
                System.out.println("Invalid growth inputs");
                return;
            }
            double rate = annualPercent / 100.0;
            double amount = principal * Math.pow(1 + rate / compoundsPerYear,
                    compoundsPerYear * years);
            if (!Double.isFinite(amount)) {
                System.out.println("Result exceeds numeric range");
                return;
            }
            System.out.printf(Locale.ROOT, "%-12s %10.2f%n", "Final amount", amount);
            System.out.printf(Locale.ROOT, "Ramp length: %.1f%n", Math.hypot(3, 4));
            System.out.printf(Locale.ROOT, "Circle area: %.2f%n", Math.PI * 2 * 2);
        }
    }
}
