import tkinter as tk
from tkinter import ttk,messagebox
import random

quiz_python_questions=[
    {
        "question":"Who is considered the creator of the Python programming language?",
        "options":["A:Bill Gates","B:Guido van Rossum","C:Mark Zuckerberg","D:Elon Musk"],
        "answer":"B:Guido van Rossum"
    },

    {
        "question":"How do you indicate a block of code in Python?",
        "options":["A:Parentheses","B:Curly brackets","C:Indentation","D: Keywords like begin and end"],
        "answer":"C:Indentation"
    },
    {
        "question":"What is the output of the expression 5 + 3 * 2?",
        "options":["A:16","B:10","C:12","D:11"],
        "answer":"D:11"
    },
    {
        "question":"Which of the following is an immutable data type in Python?",
        "options":["A:Tuple","B:Set","C:Dict","D:List"],
        "answer":"A:Tuple"
    },
    {
        "question":"What is the keyword used to define a function in Python?",
        "options":["A:Define","B:Function","C:Def","D:Func"],
        "answer":"C:Def"
    }

]

class PythonQuizBot:
    def __init__(self,root):
        self.root=root
        self.root.title="The Python quiz bot!! Wll show score at end and after question"
        self.root.geometry("500x400")
        random.shuffle(quiz_python_questions)
        self.questions=quiz_python_questions
        self.q_index=0
        self.score=0

        self.questions_label=tk.Label(root,text="",wraplength=450,font=("Arial",14))
        self.questions_label.pack(pady=10)
        


        self.questions_label=tk.Label(root,text="",wraplength=200,font=("Arial",12))
        self.questions_label.pack(pady=10)

        self.question_answer_python_quiz_label= tk.StringVar() 
        self.dropdown=ttk.Combobox(root,textvariable=self.question_answer_python_quiz_label,state="readonly",font=("Arial",13))
        self.dropdown.pack(pady=10)


        self.submit_btn=tk.Button(root,text="Select final answer!!!",command=self.check_the_correct_answer, font=("Arial",12))
        self.submit_btn.pack(pady=10)

        self.showscore_label=tk.Label(root,text="SCORE=0",font=("Arial",14))
        self.showscore_label.pack(pady=12)
        self.load_questions()

    def load_questions(self):
        if self.q_index<len(self.questions):
            q=self.questions[self.q_index]
            self.questions_label.config(text=f"Q{self.q_index+1}.{q['question']}")
            self.dropdown["values"]=q["options"]
            self.dropdown.set("select an option")
        else:
            self.end_quiz()

    def check_the_correct_answer(self):
        selected=self.question_answer_python_quiz_label.get()
        if selected==""  or selected=="Select an option to see if it is correct or wrong":
            messagebox.showwarning("There is no answer such as this","Please select a option given in the dropdown")
            return
        check_the_correct_answer=self.questions[self.q_index]["answer"]
        if selected==check_the_correct_answer:
            self.score+=1
            messagebox.showinfo("Correct",f"Very good!! keep continuing like this")
        else:
            messagebox.showerror("Wrong!!",f"Good try, but the answwer is wrong the correct answer is{check_the_correct_answer}")

        self.q_index+=1
        self.showscore_label.config(text=f"score:{self.score}")
        self.load_questions()

        def end_quiz(self):
            messagebox.showinfo(f"Quiz completed!!! Your final score was{self.score}/{len(self.questions)}")
            

if __name__=="__main__":
    root=tk.Tk()
    app=PythonQuizBot(root)
    root.mainloop()




        
