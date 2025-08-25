import html


class QuizBrain:
    """Class to create quiz object in main.py"""

    def __init__(self, q_list):
        self.question_number = 0
        self.score = 0
        self.question_list = q_list
        self.current_question = None

    def still_has_questions(self):
        """Method checks if there are more questions left or not. If it is then method returns True and if
        not then method returns False."""
        return self.question_number < len(self.question_list)

    def next_question(self):
        """Method generates the next question."""
        self.current_question = self.question_list[self.question_number]
        self.question_number += 1

        # html.unescape() method replaces all the unwanted symbols (that are placed in the data received from the API
        # endpoint) with correct symbols. For example: the double quotation symbol ( " ) is written in html as &#34.
        # Therefore, using the html.unescape() method will replace the &#34 with double quotation.
        q_text = html.unescape(self.current_question.text)
        return f"Q.{self.question_number}: {q_text}"

    def check_answer(self, user_answer):
        """Method checks if the user response (user's answer) is actually correct or not. If correct then method return
        True otherwise returns False. And also the method increases the score by 1. """
        correct_answer = self.current_question.answer
        if user_answer.lower() == correct_answer.lower():
            self.score += 1
            return True
        else:
            return False
