import java.util.Locale;
import java.util.Scanner;

public class UnitConverter {
    public static void main(String[] args) {
        try (Scanner input = new Scanner(System.in).useLocale(Locale.ROOT)) {
            System.out.println("Mode (kg-lb/lb-kg/km-mi/mi-km/c-f/f-c), then value:");
            String mode = input.next();
            double value = input.nextDouble();
            if (!Double.isFinite(value)) {
                System.out.println("Use a finite value");
                return;
            }
            double result;
            String unit;
            if (mode.equals("kg-lb") || mode.equals("lb-kg")) {
                result = mode.equals("kg-lb") ? value * 2.2046226218 : value / 2.2046226218;
                unit = mode.equals("kg-lb") ? "lb" : "kg";
            } else if (mode.equals("km-mi") || mode.equals("mi-km")) {
                result = mode.equals("km-mi") ? value / 1.609344 : value * 1.609344;
                unit = mode.equals("km-mi") ? "mi" : "km";
            } else if (mode.equals("c-f") || mode.equals("f-c")) {
                result = mode.equals("c-f") ? value * 9.0 / 5.0 + 32 : (value - 32) * 5.0 / 9.0;
                unit = mode.equals("c-f") ? "F" : "C";
            } else {
                System.out.println("Unknown conversion");
                return;
            }
            System.out.printf(Locale.ROOT, "%.2f %s%n", result, unit);
        }
    }
}
