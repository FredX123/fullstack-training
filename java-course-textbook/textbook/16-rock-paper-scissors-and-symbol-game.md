<a id="chapter-16"></a>

# Chapter 16 — Games that combine methods, arrays, and decisions

<!-- BEGIN classroom -->
[Previous: Varargs, two-dimensional arrays, and quizzes](15-varargs-2d-arrays-and-quiz.md) · [Course index](../README.md) · [Next: Classes, objects, and construction](17-classes-objects-and-constructors.md)

[Topics](#topics-and-examples) · [Examples](#example-rockpaperscissors) · **[Student worksheet](../exercises/16-rock-paper-scissors-and-symbol-game-practice.md)** · [Recap](#recap-and-next-steps)

<a id="prepare-16"></a>
**Prerequisites:** Review arrays, decisions, methods, loops and seeded randomness.

**Prepare for this chapter:**

- Open [RockPaperScissors.java](../examples/16-rock-paper-scissors-and-symbol-game/RockPaperScissors.java) and [SymbolGame.java](../examples/16-rock-paper-scissors-and-symbol-game/SymbolGame.java) with the complete nine-pair outcome table.
- Use fictional tokens. Prepare triple, adjacent-pair, nonadjacent-pair and all-distinct symbol rows.

**Prediction question:** “With balance 20, stake 5 and gross payout 10, what is the new balance? Why not simply add ten?”

<a id="route-16"></a>
## Topics and examples

- [Separate a game's rules from its random choices](#separate-a-games-rules-from-its-random-choices)
- [Track a symbol game's balance explicitly](#track-a-symbol-games-balance-explicitly)
- [Test transitions rather than lucky runs](#test-transitions-rather-than-lucky-runs)

| Example | Code and output on this page | Source |
| --- | --- | --- |
| RockPaperScissors | [View example](#example-rockpaperscissors) | [Open source](../examples/16-rock-paper-scissors-and-symbol-game/RockPaperScissors.java) |
| SymbolGame | [View example](#example-symbolgame) | [Open source](../examples/16-rock-paper-scissors-and-symbol-game/SymbolGame.java) |

**Demonstration focus:** Check deterministic rules before random choices. Use a nonadjacent pair to expose incomplete matching logic.
<!-- END classroom -->

<!-- BEGIN overview -->
<details>
<summary>Learning goals and video timestamps (expand for preparation or follow-along)</summary>

**Video:** 05:59:14–06:41:47 · **Study:** about 150 minutes, excluding exercises.

**Prerequisites:** Chapter 15. **Java baseline:** 21.

**Learning goals:**

- Course project: rock-paper-scissors; original companion game.
- Course project: slot machine; original symbol-match simulation.
- Representing state and writing a complete rule table.
- Separating random generation from outcome evaluation (supplement).

**Watch alongside:**

- [05:59:14 — rock paper scissors](https://www.youtube.com/watch?v=xTtL8E4LzTQ&t=21554s), [matching section](#separate-a-games-rules-from-its-random-choices).
- [06:15:02 — slot machine](https://www.youtube.com/watch?v=xTtL8E4LzTQ&t=22502s), [matching section](#track-a-symbol-games-balance-explicitly).

Additional reference details and testing techniques are author supplements, not claimed instructor quotations.

</details>
<!-- END overview -->

<a id="teach-16"></a>

<!-- BEGIN lesson-body -->
<a id="video-37"></a>
<a id="topic-16-01"></a>
## Separate a game's rules from its random choices

A game combines several familiar ideas: represent allowed values, accept a choice, generate another choice, evaluate rules, and decide whether to continue. Randomness can make manual exploration enjoyable, but it can also hide rule bugs. A strong design keeps outcome evaluation deterministic so every possible pairing can be checked directly.

For rock-paper-scissors there are only nine player/computer pairs. Three are draws, three are player wins, and three are player losses. Writing this table before the code prevents an incomplete chain of conditions from quietly omitting a case.

| Player \ Computer | Rock | Paper | Scissors |
| --- | --- | --- | --- |
| Rock | Draw | Loss | Win |
| Paper | Win | Draw | Loss |
| Scissors | Loss | Win | Draw |

<!-- BEGIN example:16-rock-paper-scissors-and-symbol-game/RockPaperScissors.java -->
<a id="examples-16"></a>

<a id="example-16-rockpaperscissors"></a>

### Example: RockPaperScissors

**Complete runnable example:** [RockPaperScissors.java](../examples/16-rock-paper-scissors-and-symbol-game/RockPaperScissors.java)

```java
import java.util.Locale;
import java.util.Random;
import java.util.Scanner;

public class RockPaperScissors {
    static boolean valid(String choice) {
        return choice.equals("rock") || choice.equals("paper") || choice.equals("scissors");
    }

    static String outcome(String player, String computer) {
        if (player.equals(computer)) {
            return "Draw";
        }
        boolean wins = player.equals("rock") && computer.equals("scissors")
                || player.equals("paper") && computer.equals("rock")
                || player.equals("scissors") && computer.equals("paper");
        return wins ? "Win" : "Loss";
    }

    public static void main(String[] args) {
        String[] choices = {"rock", "paper", "scissors"};
        Random random = new Random(42);
        try (Scanner input = new Scanner(System.in)) {
            System.out.println("rock/paper/scissors, or quit:");
            while (input.hasNextLine()) {
                String player = input.nextLine().strip().toLowerCase(Locale.ROOT);
                if (player.equals("quit")) {
                    break;
                }
                if (!valid(player)) {
                    System.out.println("Invalid choice");
                    continue;
                }
                String computer = choices[random.nextInt(choices.length)];
                System.out.println("Computer: " + computer + "; " + outcome(player, computer));
            }
        }
    }
}
```

Run from the `java-course-textbook` project directory (PowerShell or macOS terminal):

```text
javac --release 21 -encoding UTF-8 -d .java-build examples/16-rock-paper-scissors-and-symbol-game/RockPaperScissors.java
java -cp .java-build RockPaperScissors
```

Supply these input lines in order:

```text
rock
quit
```

Expected standard output (not including terminal echoes of typed input):

```text
rock/paper/scissors, or quit:
Computer: scissors; Win
```

[Back to this page's teaching navigation](#topics-and-examples)
<!-- END example:16-rock-paper-scissors-and-symbol-game/RockPaperScissors.java -->

The input is stripped and normalized with an explicit locale. `valid` recognizes only the three game choices; `quit` is handled before that validation. The `outcome` helper first recognizes a draw, then computes the three winning relationships, and otherwise returns loss. Its contract assumes both choices are valid. The coordinator checks the human choice and selects the computer choice from a known valid array.

The order of random calls is controlled: invalid human input does not consume a computer selection. That makes retries easier to reason about, though a different policy could be valid if documented. The loop stops on quit or EOF. A fixed seed supports the documented transcript; replacing it with a normally seeded generator changes the sequence, not the win rules.

To test the rules independently, call `outcome` for all nine valid combinations. To test the interaction, supply an invalid line followed by a valid line and quit. Those checks answer different questions: a correct rule function can still be called incorrectly by a broken input loop.

<a id="video-38"></a>
<a id="topic-16-02"></a>
## Track a symbol game's balance explicitly

The course's slot-machine demonstration combines arrays, random values, methods, and a balance. Our original companion uses text symbols and fictional play tokens. The simplified payout rule is three equal symbols → five times the bet; any pair → twice the bet; no matches → zero. The rule is a teaching choice, not a model of real machine odds or financial returns.

<!-- BEGIN example:16-rock-paper-scissors-and-symbol-game/SymbolGame.java -->
<a id="example-16-symbolgame"></a>

### Example: SymbolGame

**Complete runnable example:** [SymbolGame.java](../examples/16-rock-paper-scissors-and-symbol-game/SymbolGame.java)

```java
import java.util.Random;
import java.util.Scanner;

public class SymbolGame {
    static int payout(String[] row, int bet) {
        if (row[0].equals(row[1]) && row[1].equals(row[2])) {
            return bet * 5;
        }
        if (row[0].equals(row[1]) || row[1].equals(row[2]) || row[0].equals(row[2])) {
            return bet * 2;
        }
        return 0;
    }

    public static void main(String[] args) {
        String[] symbols = {"sun", "moon", "star"};
        Random random = new Random(42);
        int balance = 20;
        try (Scanner input = new Scanner(System.in)) {
            System.out.println("Play-token bet (1..20), or 0 to stop:");
            while (balance > 0 && input.hasNextInt()) {
                int bet = input.nextInt();
                if (bet == 0) {
                    break;
                }
                if (bet < 1 || bet > balance || bet > 20) {
                    System.out.println("Invalid bet");
                    continue;
                }
                String[] row = new String[3];
                for (int i = 0; i < row.length; i++) {
                    row[i] = symbols[random.nextInt(symbols.length)];
                }
                balance = balance - bet + payout(row, bet);
                System.out.println(String.join(" | ", row));
                System.out.println("Balance: " + balance);
            }
        }
    }
}
```

Run from the `java-course-textbook` project directory (PowerShell or macOS terminal):

```text
javac --release 21 -encoding UTF-8 -d .java-build examples/16-rock-paper-scissors-and-symbol-game/SymbolGame.java
java -cp .java-build SymbolGame
```

Supply these input lines in order:

```text
5
0
```

Expected standard output (not including terminal echoes of typed input):

```text
Play-token bet (1..20), or 0 to stop:
star | sun | sun
Balance: 25
```

[Back to this page's teaching navigation](#topics-and-examples)
<!-- END example:16-rock-paper-scissors-and-symbol-game/SymbolGame.java -->

Each accepted round subtracts the stake and then adds the gross payout. If a five-token bet earns a two-times payout, the change is minus five plus ten, a net gain of five. Distinguish **payout** from **profit**; adding the payout without subtracting the stake would inflate the balance.

The payout method checks three-of-a-kind first because that row also contains pairs. Reversing those branches would award the smaller result to a triple. The pair condition includes positions zero and two as well as adjacent positions, so `sun, moon, sun` still qualifies. An omitted nonadjacent comparison is a classic hidden case.

| Row shape | Gross payout for bet b | Net balance change |
| --- | --- | --- |
| All three equal | 5b | +4b |
| Exactly one pair | 2b | +b |
| All distinct | 0 | -b |

The bet must be positive, no larger than the balance, and no larger than twenty. Zero is a stop command and is checked separately. Because the bet and symbols are tightly bounded, a small round's arithmetic is easy to reason about. This is not a general unbounded ledger; a long-running extension should define balance limits and overflow behavior.

<a id="topic-16-03"></a>
## Test transitions rather than lucky runs

A random sample may never generate the row that exposes your bug. Feed fixed rows to the payout method: one triple, each of the three pair arrangements, and all distinct. Test zero/negative/too-large bets through the interaction. Verify that a rejected bet leaves both the balance and the random sequence unchanged under the chosen policy.

Keep display methods from mutating the model. `String.join` formats the selected row; it should not generate another row. Calling the random generator once to decide a payout and again to display symbols would show a different game from the one scored. The general lesson applies beyond games: compute a result once, then render that result.
<!-- END lesson-body -->

<!-- BEGIN practice -->
<a id="practice-16"></a>
## Student practice

**[Open the student worksheet](../exercises/16-rock-paper-scissors-and-symbol-game-practice.md)**

The worksheet contains three beginner tasks, two intermediate tasks, one challenge and discussion prompts. Use its section links to choose a stage.
<!-- END practice -->

<a id="recap-16"></a>
## Recap and next steps

Small games are integration exercises in state, validation, and complete rule coverage. Common mistakes include an incomplete win table, treating invalid input as a loss, counting gross payout as profit, and matching a pair before checking a triple. Interview questions include “How would you test random behavior reproducibly?” and “Why separate generation from evaluation?”

Check that you can derive every rock-paper-scissors result, explain the symbol balance equation, and identify all pair positions. Modify the display without changing the evaluator, then add a new payout rule only after writing its precedence and acceptance cases on paper.

<!-- BEGIN navigation -->
[Course index](../README.md) · [Student worksheet](../exercises/16-rock-paper-scissors-and-symbol-game-practice.md) · [Back to top](#chapter-16--games-that-combine-methods-arrays-and-decisions) · [Next: Classes, objects, and construction](17-classes-objects-and-constructors.md)
<!-- END navigation -->
