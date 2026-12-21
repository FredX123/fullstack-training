import java.util.Timer;
import java.util.TimerTask;

public class Countdown {
    public static void main(String[] args) {
        long period = args.length == 0 ? 1000 : Long.parseLong(args[0]);
        if (period < 10 || period > 1000) {
            System.out.println("Period must be 10..1000 ms");
            return;
        }
        Timer timer = new Timer("countdown");
        TimerTask task = new TimerTask() {
            private int remaining = 3;
            @Override
            public void run() {
                if (remaining == 0) {
                    System.out.println("Done");
                    timer.cancel();
                } else {
                    System.out.println(remaining);
                    remaining--;
                }
            }
        };
        timer.schedule(task, 0, period);
    }
}
