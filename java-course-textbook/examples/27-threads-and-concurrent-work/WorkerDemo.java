public class WorkerDemo {
    static class Counter {
        private int count;
        synchronized void increment() { count++; }
        synchronized int value() { return count; }
    }

    static class CountWork implements Runnable {
        private final Counter counter;
        CountWork(Counter counter) { this.counter = counter; }
        @Override
        public void run() {
            for (int i = 0; i < 1000; i++) {
                if (Thread.currentThread().isInterrupted()) {
                    return;
                }
                counter.increment();
            }
        }
    }

    public static void main(String[] args) throws InterruptedException {
        Counter counter = new Counter();
        Thread first = new Thread(new CountWork(counter), "first");
        Thread second = new Thread(new CountWork(counter), "second");
        first.start();
        second.start();
        first.join();
        second.join();
        System.out.println("Completed: " + counter.value());
        Thread sleeper = new Thread(() -> {
            try {
                Thread.sleep(5000);
            } catch (InterruptedException error) {
                Thread.currentThread().interrupt();
            }
        }, "sleeper");
        sleeper.start();
        sleeper.interrupt();
        sleeper.join();
        System.out.println("Sleeper stopped: " + !sleeper.isAlive());
    }
}
