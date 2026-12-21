public class OwnershipDemo {
    static class Exhibit {
        private final String title;
        private int capacity;

        Exhibit(String title, int capacity) {
            if (title == null || title.isBlank()) {
                throw new IllegalArgumentException("Title required");
            }
            this.title = title;
            setCapacity(capacity);
        }

        void setCapacity(int capacity) {
            if (capacity < 1) {
                throw new IllegalArgumentException("Capacity must be positive");
            }
            this.capacity = capacity;
        }

        int getCapacity() { return capacity; }
        String getTitle() { return title; }
    }

    static class Catalogue {
        private final Exhibit[] exhibits;
        Catalogue(Exhibit[] exhibits) { this.exhibits = exhibits.clone(); }
        String firstTitle() { return exhibits[0].getTitle(); }
    }

    static class Projector {
        private final Lamp lamp = new Lamp();
        private static class Lamp {
            String light() { return "light on"; }
        }
        String start() { return lamp.light(); }
    }

    public static void main(String[] args) {
        Exhibit exhibit = new Exhibit("Prisms", 10);
        Catalogue catalogue = new Catalogue(new Exhibit[] {exhibit});
        System.out.println(catalogue.firstTitle() + ": " + exhibit.getCapacity());
        try {
            exhibit.setCapacity(0);
        } catch (IllegalArgumentException error) {
            System.out.println(error.getMessage());
        }
        System.out.println("Still: " + exhibit.getCapacity());
        System.out.println(new Projector().start());
    }
}
