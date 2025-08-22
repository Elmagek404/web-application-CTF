from flask import Flask, request, render_template ,redirect
app = Flask(__name__)

@app.route("/")
def redir():
    return redirect("/home")


@app.route("/home",methods=['POST','GET'])
def chall():
    black_list=["/etc/passwd","/etc/shdow"]
    if request.method=="POST":
        age=request.form.get("year")
        hidded_input=request.form.get("CSRF-TOKEN")
        if age:
            try:
                result=2025 - int(age)
                if result<0:
                    result2="invalid Year"
                    return render_template("CTF5.html",result2=result2)
                else: 
                    return render_template("CTF5.html",result=result)
            except ValueError:
                result="You Dameged our Calculator"
                return render_template("CTF5.html",result=result)
        if hidded_input:
            if hidded_input in black_list or hidded_input.startswith(".."):
                return render_template("CTF5.html")
            else:
                try:
                    with open(hidded_input,"r") as file:
                        flag= file.readlines()
                        return render_template("CTF5.html",flag=flag)
                except FileExistsError:
                    return render_template("CTF5.html")
                    
    return render_template("CTF5.html")

@app.route('/send',methods=['GET','POST'])
def send_flag():
    if request.method=='POST':
        Secret_Key=request.form.get("Secret_Key")
        Fill_Name=request.form.get("Fill_Name")
        file=open("Flags.txt","a") 
        file.write(f"{Fill_Name} ----->")
        file.write(f"{Secret_Key}\n")
        return render_template("success.html")
    return render_template("success.html")

if __name__ == "__main__":
    app.run(debug=True)
