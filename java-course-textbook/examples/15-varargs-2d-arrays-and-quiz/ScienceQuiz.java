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
