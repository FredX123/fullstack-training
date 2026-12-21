public class NotificationDemo {
    static class Notification {
        private final String text;

        Notification(String text) {
            this.text = text;
        }

        String render() {
            return text;
        }

        @Override
        public String toString() {
            return "Notification[" + text + "]";
        }
    }

    static class ScreenNotification extends Notification {
        ScreenNotification(String text) {
            super(text);
        }

        @Override
        String render() {
            return "SCREEN: " + super.render();
        }
    }

    public static void main(String[] args) {
        Notification note = new ScreenNotification("Room open");
        System.out.println(note.render());
        System.out.println(note);
    }
}
