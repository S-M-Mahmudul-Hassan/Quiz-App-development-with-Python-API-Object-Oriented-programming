from question_model_for_day34_quiz_app import Question
from data_for_day34_quizz_app import question_data
from quiz_brain_for_day34_quiz_app import QuizBrain
from ui_for_day34_quiz_app import QuizInterface

# "question_bank" is the list of objects. Each object has 1 question and 1 answer.
question_bank = []
for question in question_data: # question_data is received from data received from the API.
    question_text = question["question"] # Each of item from question_data is a dictionary which has one key
                                        # named "question" and the value of this key is the actual question of the quiz.
    question_answer = question["correct_answer"] # Same to the above line for "question". Each dictionary has
                                                # one "answer" as key to the value which is actually the answer.
    new_question = Question(question_text, question_answer) # By using the Question() class a new object
                                                            # named "new_question" is created which is needed
                                                            #because this object is added to the list of objects names
                                                            # "question_bank".
    question_bank.append(new_question)          # "question_bank" list is created where each item is an object.

# "quiz" is the object created from QuizBrain class of quiz_brain module.
quiz = QuizBrain(question_bank)

# quiz object is passed as an instance to the QuizInterface class so that the methods of the quiz object (which is
# created from QuizBrain class) can be used in the QuizInterface class.
quiz_ui = QuizInterface(quiz)
