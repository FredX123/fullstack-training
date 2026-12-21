public class ExhibitDemo {
    static class Exhibit {
        String title;
        int visitors;

        Exhibit(String title) {
            this(title, 0);
        }

        Exhibit(String title, int visitors) {
            this.title = title;
            this.visitors = visitors;
        }

        void admit() {
            visitors++;
        }
    }

    public static void main(String[] args) {
        Exhibit first = new Exhibit("Light");
        Exhibit second = new Exhibit("Sound", 4);
        Exhibit alias = first;
        alias.admit();
        System.out.println(first.title + ": " + first.visitors);
        System.out.println(second.title + ": " + second.visitors);
        System.out.println("Same object: " + (alias == first));
    }
}
