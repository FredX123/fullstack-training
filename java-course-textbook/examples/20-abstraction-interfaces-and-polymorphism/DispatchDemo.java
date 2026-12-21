import java.util.Locale;
import java.util.Scanner;

public class DispatchDemo {
    interface Drawable {
        String draw();
    }

    abstract static class Shape implements Drawable {
        abstract double area();
    }

    static class Square extends Shape {
        final double side;
        Square(double side) { this.side = side; }
        @Override double area() { return side * side; }
        @Override public String draw() { return "square"; }
    }

    static class Circle extends Shape {
        final double radius;
        Circle(double radius) { this.radius = radius; }
        @Override double area() { return Math.PI * radius * radius; }
        @Override public String draw() { return "circle"; }
    }

    public static void main(String[] args) {
        try (Scanner input = new Scanner(System.in)) {
            System.out.println("Shape (square/circle):");
            String choice = input.nextLine();
            Shape selected;
            if (choice.equals("square")) {
                selected = new Square(3);
            } else if (choice.equals("circle")) {
                selected = new Circle(2);
            } else {
                System.out.println("Unknown shape");
                return;
            }
            Drawable drawing = selected;
            System.out.printf(Locale.ROOT, "%s area: %.2f%n", drawing.draw(), selected.area());
        }
    }
}
