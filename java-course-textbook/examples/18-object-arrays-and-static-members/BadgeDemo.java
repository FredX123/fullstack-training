public class BadgeDemo {
    static class Badge {
        static int created;
        final String name;
        int visits;

        Badge(String name) {
            this.name = name;
            created++;
        }
    }

    public static void main(String[] args) {
        Badge[] badges = new Badge[3];
        badges[0] = new Badge("Mina");
        badges[1] = new Badge("Leo");
        for (Badge badge : badges) {
            if (badge != null) {
                badge.visits++;
                System.out.println(badge.name + ": " + badge.visits);
            }
        }
        System.out.println("Created: " + Badge.created);
    }
}
