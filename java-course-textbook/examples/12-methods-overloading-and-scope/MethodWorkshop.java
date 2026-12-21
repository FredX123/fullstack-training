public class MethodWorkshop {
    static int perimeter(int width, int height) {
        return 2 * (width + height);
    }

    static double perimeter(double radius) {
        return 2 * Math.PI * radius;
    }

    static void change(int value, int[] readings) {
        value = 99;
        readings[0] = 99;
        readings = new int[] {0};
    }

    public static void main(String[] args) {
        int width = 3;
        int[] readings = {5};
        System.out.println("Rectangle: " + perimeter(width, 4));
        System.out.printf(java.util.Locale.ROOT, "Circle: %.2f%n", perimeter(2.0));
        change(width, readings);
        System.out.println("Width: " + width + ", first reading: " + readings[0]);
    }
}
