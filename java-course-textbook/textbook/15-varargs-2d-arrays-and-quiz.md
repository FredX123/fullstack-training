<a id="chapter-15"></a>

# Chapter 15 — Varargs, two-dimensional arrays, and quizzes

<!-- BEGIN classroom -->
[Previous: Arrays, input, and linear search](14-arrays-input-and-linear-search.md) · [Course index](../README.md) · [Next: Games that combine methods, arrays, and decisions](16-rock-paper-scissors-and-symbol-game.md)

[Topics](#topics-and-examples) · [Examples](#example-sciencequiz) · **[Student worksheet](../exercises/15-varargs-2d-arrays-and-quiz-practice.md)** · [Recap](#recap-and-next-steps)

<a id="prepare-15"></a>
**Prerequisites:** Review array traversal, methods and basic scoring.

**Prepare for this chapter:**

- Open [ScienceQuiz.java](../examples/15-varargs-2d-arrays-and-quiz/ScienceQuiz.java); prepare all-correct inputs 1/2 and all-wrong inputs 2/1.
- Draw aligned questions, choices and answers, then a separate ragged array.

**Prediction question:** “Displayed choices start at one while indices start at zero. Where should that conversion happen?”

<a id="route-15"></a>
## Topics and examples

- [Accept a variable number of arguments](#accept-a-variable-number-of-arguments)
- [Two dimensions are arrays containing arrays](#two-dimensions-are-arrays-containing-arrays)
- [Keep a quiz's related data aligned](#keep-a-quizs-related-data-aligned)
- [Decide how a wrong answer differs from invalid input](#decide-how-a-wrong-answer-differs-from-invalid-input)

| Example | Code and output on this page | Source |
| --- | --- | --- |
| ScienceQuiz | [View example](#example-sciencequiz) | [Open source](../examples/15-varargs-2d-arrays-and-quiz/ScienceQuiz.java) |

**Demonstration focus:** Explain an empty varargs sum, then trace questions and options. After changing a question, check parallel-array alignment.
<!-- END classroom -->

<!-- BEGIN overview -->
<details>
<summary>Learning goals and video timestamps (expand for preparation or follow-along)</summary>

**Video:** 05:28:07–05:59:14 · **Study:** about 120 minutes, excluding exercises.

**Prerequisites:** Chapter 14. **Java baseline:** 21.

**Learning goals:**

- Variable-length arguments and array-backed parameters.
- Arrays of arrays and rectangular or ragged data.
- Course project: quiz; original short science quiz.
- Keeping questions, options, and answers consistent.

**Watch alongside:**

- [05:28:07 — varargs](https://www.youtube.com/watch?v=xTtL8E4LzTQ&t=19687s), [matching section](#accept-a-variable-number-of-arguments).
- [05:34:36 — 2d arrays](https://www.youtube.com/watch?v=xTtL8E4LzTQ&t=20076s), [matching section](#two-dimensions-are-arrays-containing-arrays).
- [05:44:13 — quiz game](https://www.youtube.com/watch?v=xTtL8E4LzTQ&t=20653s), [matching section](#keep-a-quizs-related-data-aligned).

Additional reference details and testing techniques are author supplements, not claimed instructor quotations.

</details>
<!-- END overview -->

<a id="teach-15"></a>

<!-- BEGIN lesson-body -->
<a id="video-34"></a>
<a id="topic-15-01"></a>
## Accept a variable number of arguments

A varargs parameter lets callers supply zero or more arguments of one component type. `static int total(int... scores)` accepts calls such as `total()`, `total(1)`, and `total(1, 0, 1)`. Inside the method, `scores` is an int array. A caller can also pass an existing int array directly.

Varargs is call-site convenience, not an unlimited new data structure. A method can have at most one varargs parameter, and it must be the final parameter. You cannot declare both `total(int[])` and `total(int...)` as distinct overloads because they have the same relevant array parameter type. Keep overloads unambiguous when combining varargs with other signatures.

The sum loop returns zero for an empty array because zero is the additive identity. An average has no equally obvious result for zero readings, so it needs a different empty-input contract. Decide whether to reject that case or represent absence rather than accidentally dividing by zero. General sum methods can also overflow; the small quiz scores stay within a deliberately tiny range.

<a id="video-35"></a>
<a id="topic-15-02"></a>
## Two dimensions are arrays containing arrays

`String[][] choices` is an array whose elements refer to string arrays. A rectangular two-by-two arrangement is one possible shape, not a requirement. Java permits rows of different lengths and null row references. When traversing a potentially ragged array, use each row's own length rather than assuming every row matches row zero.

```mermaid
flowchart LR
    C[choices array] --> R0[row 0 array]
    C --> R1[row 1 array]
    R0 --> A[1. Sun]
    R0 --> B[2. Moon]
    R1 --> D[1. Oxygen]
    R1 --> E[2. Water]
```

The diagram shows separate row objects, not a single guaranteed contiguous rectangle. Accessing `choices[1][0]` first selects row one, then element zero of that row. The two bounds must both be valid. An exception can therefore result from the outer index, the inner index, or a null row; inspect which assumption failed.

<a id="video-36"></a>
<a id="topic-15-03"></a>
## Keep a quiz's related data aligned

The course demonstrates a quiz with questions, choices, and correct answers. Our original companion contains two short science questions. One array stores question text, a two-dimensional array stores each question's options, and a third array stores the correct displayed answer number. The same outer index links these arrays.

<!-- BEGIN example:15-varargs-2d-arrays-and-quiz/ScienceQuiz.java -->
<a id="examples-15"></a>

<a id="example-15-sciencequiz"></a>

### Example: ScienceQuiz

**Complete runnable example:** [ScienceQuiz.java](../examples/15-varargs-2d-arrays-and-quiz/ScienceQuiz.java)

```java
import java.util.Scanner;

public class ScienceQuiz {
    static int total(int... scores) {
        int sum = 0;
        for (int score : scores) {
            sum += score;
        }
        return sum;
    }

    public static void main(String[] args) {
        String[] questions = {"Which is a star?", "What freezes at 0 C (at standard pressure)?"};
        String[][] choices = {{"1. Sun", "2. Moon"}, {"1. Oxygen", "2. Water"}};
        int[] answers = {1, 2};
        int[] scores = new int[questions.length];
        try (Scanner input = new Scanner(System.in)) {
            for (int i = 0; i < questions.length; i++) {
                System.out.println(questions[i]);
                for (String choice : choices[i]) {
                    System.out.println(choice);
                }
                int guess = input.nextInt();
                scores[i] = guess == answers[i] ? 1 : 0;
            }
        }
        System.out.println("Score: " + total(scores) + "/" + questions.length);
    }
}
```

Run from the `java-course-textbook` project directory (PowerShell or macOS terminal):

```text
javac --release 21 -encoding UTF-8 -d .java-build examples/15-varargs-2d-arrays-and-quiz/ScienceQuiz.java
java -cp .java-build ScienceQuiz
```

Supply these input lines in order:

```text
1
2
```

Expected standard output (not including terminal echoes of typed input):

```text
Which is a star?
1. Sun
2. Moon
What freezes at 0 C (at standard pressure)?
1. Oxygen
2. Water
Score: 2/2
```

[Back to this page's teaching navigation](#topics-and-examples)
<!-- END example:15-varargs-2d-arrays-and-quiz/ScienceQuiz.java -->

For each question, the outer loop prints its text. An enhanced-for loop prints that question's choices without needing their indices. The program reads a numeric guess and stores either one or zero in the corresponding score slot. `total(scores)` then demonstrates passing an existing array to a varargs method.

Displayed choices start at one for a person, while Java array indices start at zero. The answer array deliberately stores displayed numbers, so the code compares the guess directly with `answers[i]`; it does not subtract one and accidentally mix conventions. If you instead stored correct option indices, you would need to convert the user's answer at a well-defined boundary.

Parallel arrays work for this small example but have an important invariant: the question, row of choices, correct answer, and score must all refer to the same question at each index. Adding a question to only one array breaks that relationship. After learning classes, a `Question` object containing its own text, choices, and answer can make the relationship harder to violate. Do not make that refactor before understanding the simpler representation.

<a id="topic-15-04"></a>
## Decide how a wrong answer differs from invalid input

Currently any well-formed integer other than the correct answer scores zero. That includes a choice outside the displayed range. An extension could reject out-of-range answers and ask again rather than counting them as wrong. Those are different policies; neither should emerge accidentally from the code. Nonnumeric input still violates this demonstration's numeric-token assumption.

Test all correct, all wrong, and a mix. Also check a ragged set of choices if you modify the questions. A quiz with no questions needs a defined summary, especially if you add a percentage calculation. `score / questions.length` is integer division if both values are ints, and division by an empty count is invalid. Use a guarded double calculation when a percentage is required.

A useful debugging habit is to inspect the shared outer index and the three associated values together. If the printed question is correct but grading is wrong, compare its answer entry and numbering convention before changing the scoring formula. A program can compile perfectly while its related data is misaligned.
<!-- END lesson-body -->

<!-- BEGIN practice -->
<a id="practice-15"></a>
## Student practice

**[Open the student worksheet](../exercises/15-varargs-2d-arrays-and-quiz-practice.md)**

The worksheet contains three beginner tasks, two intermediate tasks, one challenge and discussion prompts. Use its section links to choose a stage.
<!-- END practice -->

<a id="recap-15"></a>
## Recap and next steps

Varargs exposes an array through convenient calling syntax, and a 2D Java array contains row references. Common mistakes include assuming every row has equal length, using the outer length for inner traversal, confusing displayed choice numbers with indices, and adding inconsistent parallel-array entries. Interview questions include “What type is a varargs parameter inside its method?” and “Can a Java two-dimensional array be ragged?”

Check that you can trace both loop levels, explain how the score array is populated, and predict the empty sum. Add a third original question and verify both the all-correct and all-wrong cases without changing the scoring algorithm.

<!-- BEGIN navigation -->
[Course index](../README.md) · [Student worksheet](../exercises/15-varargs-2d-arrays-and-quiz-practice.md) · [Back to top](#chapter-15--varargs-two-dimensional-arrays-and-quizzes) · [Next: Games that combine methods, arrays, and decisions](16-rock-paper-scissors-and-symbol-game.md)
<!-- END navigation -->
