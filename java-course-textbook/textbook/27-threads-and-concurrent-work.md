<a id="chapter-27"></a>

# Chapter 27 — Threads and concurrent work

<!-- BEGIN classroom -->
[Previous: Generic types, maps, and enums](26-generics-maps-and-enums.md) · [Course index](../README.md) · [Next: Final project: a small alarm clock](28-alarm-clock-project.md)

[Topics](#topics-and-examples) · [Examples](#example-workerdemo) · **[Student worksheet](../exercises/27-threads-and-concurrent-work-practice.md)** · [Recap](#recap-and-next-steps)

<a id="prepare-27"></a>
**Prerequisites:** Review Runnable/interfaces, shared objects and Chapter 25 task lifetimes.

**Prepare for this chapter:**

- Open [WorkerDemo.java](../examples/27-threads-and-concurrent-work/WorkerDemo.java) and draw main, two counters and sleeper on a timeline.
- Confirm finite termination; do not use one thread-print order as a guaranteed result.

**Prediction question:** “Why can uncoordinated count++ lose updates? Does sleep prove another thread completed?”

<a id="route-27"></a>
## Topics and examples

- [Separate a unit of work from a thread that executes it](#separate-a-unit-of-work-from-a-thread-that-executes-it)
- [Coordinate completion explicitly](#coordinate-completion-explicitly)
- [Supplemental: protect a shared invariant](#supplemental-protect-a-shared-invariant)
- [Interruption is a cooperative request](#interruption-is-a-cooperative-request)

| Example | Code and output on this page | Source |
| --- | --- | --- |
| WorkerDemo | [View example](#example-workerdemo) | [Open source](../examples/27-threads-and-concurrent-work/WorkerDemo.java) |

**Demonstration focus:** Compare direct run with start, then assign responsibilities to start, join, synchronized updates and interrupt. Discuss the invariant before interleavings.
<!-- END classroom -->

<!-- BEGIN overview -->
<details>
<summary>Learning goals and video timestamps (expand for preparation or follow-along)</summary>

**Video:** 11:12:45–11:31:02 · **Study:** about 120 minutes, excluding exercises.

**Prerequisites:** Chapter 26. **Java baseline:** 21.

**Learning goals:**

- Thread and Runnable.
- Starting, sleeping, joining, and interruption.
- Concurrent work and nondeterministic output.
- Shared state, visibility, and a small safe example (supplement).
- Concurrency versus parallel execution.

**Watch alongside:**

- [11:12:45 — threading](https://www.youtube.com/watch?v=xTtL8E4LzTQ&t=40365s), [matching section](#separate-a-unit-of-work-from-a-thread-that-executes-it).
- [11:23:04 — multithreading](https://www.youtube.com/watch?v=xTtL8E4LzTQ&t=40984s), [matching section](#coordinate-completion-explicitly).

Additional reference details and testing techniques are author supplements, not claimed instructor quotations.

</details>
<!-- END overview -->

<a id="teach-27"></a>

<!-- BEGIN lesson-body -->
<a id="video-69"></a>
<a id="topic-27-01"></a>
## Separate a unit of work from a thread that executes it

A thread is a path of execution in a program. Multiple threads can make progress concurrently, but this does not guarantee they run on different processors at exactly the same moment. Concurrency is overlapping progress; parallel execution is simultaneous execution on suitable resources. A single-core scheduler can interleave concurrent tasks.

Runnable describes work through a `run()` method. A Thread can execute that work when you call start. Calling run directly is an ordinary method call on the current thread; it does not create a new execution path. A Thread object can be started only once. For another execution, create another thread or use an appropriate reusable execution facility.

The course presents extending Thread and implementing Runnable. Prefer separating work with Runnable when inheritance from Thread provides no particular benefit. This lets the work remain independent of one execution mechanism and avoids spending the class's single superclass relationship on a scheduling detail.

<a id="video-70"></a>
<a id="topic-27-02"></a>
## Coordinate completion explicitly

<!-- BEGIN example:27-threads-and-concurrent-work/WorkerDemo.java -->
<a id="examples-27"></a>

<a id="example-27-workerdemo"></a>

### Example: WorkerDemo

**Complete runnable example:** [WorkerDemo.java](../examples/27-threads-and-concurrent-work/WorkerDemo.java)

```java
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
```

Run from the `java-course-textbook` project directory (PowerShell or macOS terminal):

```text
javac --release 21 -encoding UTF-8 -d .java-build examples/27-threads-and-concurrent-work/WorkerDemo.java
java -cp .java-build WorkerDemo
```

Expected standard output (not including terminal echoes of typed input):

```text
Completed: 2000
Sleeper stopped: true
```

[Back to this page's teaching navigation](#topics-and-examples)
<!-- END example:27-threads-and-concurrent-work/WorkerDemo.java -->

The first two threads each request one thousand increments. The main thread starts both before joining either, allowing their work to overlap. `join()` waits for the selected thread to finish and establishes visibility of that thread's completed actions to the joining thread. Printing a shared result before joining could observe unfinished work.

```mermaid
sequenceDiagram
    participant M as main
    participant A as first worker
    participant B as second worker
    M->>A: start
    M->>B: start
    A->>A: increment under lock
    B->>B: increment under lock
    M->>A: join
    M->>B: join
    M->>M: print completed total
```

Thread scheduling does not promise a particular interleaving of individual increments. The program therefore prints only after both workers have finished, producing a stable final total instead of claiming an exact interleaving. A console trace with one observed order is an example, not proof that all runs use that order.

<a id="topic-27-03"></a>
## Supplemental: protect a shared invariant

`count++` is a compound read/modify/write operation. Without coordination, two threads can read the same old value and both write the same incremented value, losing an update. Making the field volatile would address some visibility concerns but would not make the whole increment atomic.

The small Counter uses synchronized methods. Calls on the same Counter object acquire the same monitor, preventing increments from overlapping in a way that violates the count invariant. The synchronized read also uses that monitor. This is a deliberately small introduction; synchronized does not magically make every combination of separately synchronized operations into one atomic transaction.

Race defects can be nondeterministic. Removing synchronization and observing two thousand once does not prove the unsafe version is correct. Reason from possible interleavings, then use repeated or targeted tests as supporting evidence. Do not write a test that expects a race to fail on every run; correct scheduling can accidentally conceal it.

<a id="topic-27-04"></a>
## Interruption is a cooperative request

The sleeper demonstrates cancellation. `interrupt()` requests that a thread stop or otherwise react according to its contract. It does not forcibly kill arbitrary Java code. A sleeping thread responds by throwing InterruptedException; code running a computational loop can check the interrupted status. The count worker checks it each iteration.

The catch restores the interrupted flag with `Thread.currentThread().interrupt()` and then returns from the lambda body. Restoring is useful when a method cannot propagate InterruptedException and callers or surrounding code may need the signal. Do not catch the exception and continue sleeping forever as though cancellation never happened.

The interrupt may arrive before the sleeper begins sleeping or while it is asleep. Either way, this task's contract leads to termination, and join confirms it stopped. By contrast, sleep is not a reliable coordination mechanism for proving another thread completed. Use join or a suitable synchronization primitive for that fact.
<!-- END lesson-body -->

<!-- BEGIN practice -->
<a id="practice-27"></a>
## Student practice

**[Open the student worksheet](../exercises/27-threads-and-concurrent-work-practice.md)**

The worksheet contains three beginner tasks, two intermediate tasks, one challenge and discussion prompts. Use its section links to choose a stage.
<!-- END practice -->

<a id="recap-27"></a>
## Recap and next steps

Threads execute work, start creates a new execution path, join waits for completion, and interruption requests cooperation. Shared compound updates need a clear synchronization policy. Common mistakes include calling run instead of start, assuming print order, relying on sleep for correctness, treating volatile increment as atomic, and swallowing interruption. Interview questions include “Why can count++ lose updates?” and “What does join establish beyond waiting?”

Check that you can explain why the final count is stable without predicting worker order, and why the sleeper can be interrupted immediately after start. The [Thread API](https://docs.oracle.com/en/java/javase/21/docs/api/java.base/java/lang/Thread.html) documents these lifecycle operations. Modify the work size while preserving bounded execution and a single clear state owner.

<!-- BEGIN navigation -->
[Course index](../README.md) · [Student worksheet](../exercises/27-threads-and-concurrent-work-practice.md) · [Back to top](#chapter-27--threads-and-concurrent-work) · [Next: Final project: a small alarm clock](28-alarm-clock-project.md)
<!-- END navigation -->
