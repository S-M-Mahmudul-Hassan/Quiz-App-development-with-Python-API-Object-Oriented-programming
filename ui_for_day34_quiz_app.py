from tkinter import *
from quiz_brain_for_day34_quiz_app import QuizBrain
from tkinter import messagebox

THEME_COLOR = "#375362"

messagebox.showinfo(title="Quiz App on Computer Science",
                                         message="This quiz app asks 10 random questions on computer science from "
                                                 "'https://opentdb.com/'. \n\nIf the answer is correct and the window "
                                                 "will be green and if wrong then it will be red. Good luck!")


class QuizInterface:
    """Class to create object for quiz interface"""

    # The object named 'quiz' that was created from QuizBrain is passed as instance in this class which is
    # captured by the name as 'quiz_brain' here and the reference class name "QuizBrain" needs to be mentioned here to
    # allow this class to be able to use all the methods of quiz object. Check the "main.py" or "(42)_day34_quiz_app.py"
    # to see where the object from QuizInterface is constructed.
    def __init__(self, quiz_brain: QuizBrain):

        self.quiz = quiz_brain

        self.window = Tk()
        self.window.title = "Quizler"
        self.window.config(padx=20, pady=20, bg=THEME_COLOR)

        self.score_label = Label(text="Score: 0", fg="white", bg=THEME_COLOR, font=("Arial", 20, "normal"))
        self.score_label.grid(row=0, column=1)

        self.canvas = Canvas(width=300, height=250, bg="white")
        self.question_text = self.canvas.create_text(150, 125,
                                                     width=280,
                                                     text="testing",
                                                     fill=THEME_COLOR,
                                                     font=("Arial", 20, "italic"))
        self.canvas.grid(column=0, row=1, columnspan=2, pady=50)

        true_image = PhotoImage(file="true_for_day34_quiz_app.png")
        self.true_button = Button(image=true_image, highlightthickness=0, command=self.true_pressed)
        self.true_button.grid(row=2, column=0)

        false_image = PhotoImage(file="false_for_day34_quiz_app.png")
        self.false_button = Button(image=false_image, highlightthickness=0, command=self.false_pressed)
        self.false_button.grid(row=2, column=1)

        # The get_next_question() method needs to be called before window.mainloop() since the mainloop() is looping
        # the GUI window to listen to any instruction on the window like keyboard key or mouse click etc.
        self.get_next_question()

        self.window.mainloop()

        ### Note: if the word "slef" not used for any attribute/variable in a class then those attributes will be
        ### usable outside of the class that means the object created from that class will bot be able to use those
        ### attributes that dont have the word "self".

    def get_next_question(self):
        """Method to generate the next question."""

        # canvas.itemconfig(): This method is used to configure the properties of individual items (shapes, images,
        # text, etc.) that have been created on the canvas. It allows you to change attributes like fill color, outline
        # width, text content, or coordinates of specific items.

        # canvas.config(): This method is used to configure the properties of the canvas itself, such as its background
        # color, width, or height. It affects the overall appearance and behavior of the canvas widget.

        self.canvas.config(bg="white")
        if self.quiz.still_has_questions():
            self.score_label.config(text=f"Score: {self.quiz.score}")
            q_text = self.quiz.next_question()  # self.quiz attribute was created in __init__ method.
            self.canvas.itemconfig(self.question_text, text=q_text)
        else:
            self.canvas.itemconfig(self.question_text,
                                   text=f"You've finished the quiz! You score is shown above."
                                        f"\nYou can close the window.")
            self.true_button.config(state="disabled")
            self.false_button.config(state="disabled")

    def true_pressed(self):
        """Method to create the boolean value 'True' to the give_feedback() method."""
        is_right = self.quiz.check_answer("True")
        self.give_feedback(is_right)

    def false_pressed(self):
        """Method to create the boolean value 'False' to the give_feedback() method."""
        is_right = self.quiz.check_answer("False")
        self.give_feedback(is_right)

    def give_feedback(self, is_right):
        """Method to change the canvas from white to green (when answer is correct) or red (when answer is wrong).
        This method also waits for 1000ms or 1 sec to go to the next question with self.get_next_question() method.
        The canvas resets to white once the next question is generated on canvas which is done in
        the self.get_next_question() method."""
        if is_right:
            self.canvas.config(bg="green")
        else:
            self.canvas.config(bg="red")
        self.window.after(1000, self.get_next_question)
