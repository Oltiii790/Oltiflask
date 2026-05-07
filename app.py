from flask import Flask , render_template,request,redirect,session,send_file
import time
import pymysql
import os
from werkzeug.security import generate_password_hash, check_password_hash
app=Flask(__name__)

app.secret_key = "secret123"








#krijon aplikacionin  eflask

# @app.route("/welcome")
# def welcome():
#     return "<h1> welcome te web development with Flask </h1>"



# @app.route("/home")

# def home():
#     return "<h1>  welcome home  </h1>"

# @app.route("/products")
# def producsts():
#     return "<h1>  welcome  to products page  </h1>"

# @app.route("/servies")
# def services():
#     return "<h1>  services page </h1>"

# @app.route("/index")
# def index():
#     return render_template("index.html") #ketu ben lidhjen e app.py qka do qe shkruj tek index .html e shfaqi me app . py veq mduhet /index me bo
#                                           #olt e ke komentu von mos harro  

# @app.route("/funksioni/<name>") #name eshte parameter 
# def studenti(name):
#     return f"hello{name}"


# # @app.route("/student/<name>")
# # def student(name):
# #         return render_template("student.html",name=name)

# # @app.route("/student/<int:number>")
# # def square(number):
# #      return render_template('student.html', number=number)
# #      #return f"Square of {number} is {number * number}" 




# @app.route("/nota/<int:score>")
# def student(score):
#         return render_template("nota.html",score=score)


# @app.route("/ex1/<name>/<surname>")
# def ex1(name,surname):
#      return render_template('ex1.html',name=name,surname=surname)

# @app.route("/ex1/<int:nr1>/<int:nr2>")
# def ex2(nr1,nr2):
#      shuma=nr1 +nr2
#      return render_template("ex1.html" ,nr1=nr1,nr2=nr2,shuma=shuma)



# @app.route("/calculator")
# def calculator():

#     a = request.args.get("a")
#     b = request.args.get("b")
#     op = request.args.get("op")

#     result = None
#     error = None

#     if a and b and op:
#         try:
#             a = int(a)
#             b = int(b)

#             if op == "add":
#                 result = a + b
#             elif op == "sub":
#                 result = a - b
#             elif op == "prod":
#                 result = a * b
#             elif op == "div":
#                 result = a / b
 
#         except:
#             error="ju lutem shkruani vetem nuumra"

      

#     return render_template(
#         "ex4.html",
#         result=result,
#         error=error
#     )




    #post

# @app.route('/postforma')
# def forma():
#     return render_template("ex5p.html")

# @app.route("/emri",methods=["POST"])
# def emri():
#     emri =request.form.get("emri")
#     return render_template("ex5p.html",emri=emri)



# @app.route('/kursi')
# def course():
#     return render_template("ex6.html")c


# @app.route("/kursi2" ,methods=["POST"])
# def kursi():
#     kursi=request.form.get("kursi")
#     return render_template("ex6.html",kursi=kursi)


# #######################################################


# @app.route('/opendata')
# def data2():
#     return render_template('data.html')




# @app.route("/datadata",methods=["POST"])
# def datadata():
#     emri=request.form.get("emri")
#     mosha=request.form.get("mosha")
#     qyteti=request.form.get("qyteti")



#     return render_template("data.html",emri=emri,mosha=mosha,qyteti=qyteti)



# ####### shum mee rendsi 

# @app.route("/hellohello",methods=["GET","POST"])
# def home():
#     result=None

#     if request.method =="POST":
#         name=request.form.get("name")
#         result=f"pershendetje {name}"

#     return render_template("ex3.html",result=result)


# @app.route("/hommee",methods=["GET","POST"])
# def hommee():
#     result=None

#     if request.method =="POST":
#         name =request.form.get("name")
#         action=request.form.get("action")

#         if action =="hello":
#             result= f"Pershendetje {name}"
#         elif action =="bye":
#             result =f"Lamtumire {name}"

#     return render_template("ex/hommee.html",result=result)




#ne ket e rresht ka me fillu nderlidhja python flask me databaz


#1.lidhja me serverin

# def get_server_connection():
#     return pymysql.connect(
#             host="localhost",
#             user="root",
#             password="",
#             cursorclass=pymysql.cursors.DictCursor)

# #lidhja me databaz
# def setup_database():
#     conn=get_server_connection()
#     cursor=conn.cursor()

#     cursor.execute("CREATE DATABASE IF NOT EXISTS flask")
#     cursor.execute("USE flask")


#     cursor.execute("""
#             CREATE TABLE IF NOT EXISTS students(
#                   id INT AUTO_INCREMENT PRIMARY KEY,
#                   name VARCHAR (50)  NOT NULL
#              )""" )
    
#     conn.commit()
#     cursor.close()
#     conn.close()
    



# #lidhja me serverin dhe databazen

# def get_db_connection():
#     return pymysql.connect(

#         host="localhost",
#         user="root",
#         password="",
#         database="flask",
#         cursorclass=pymysql.cursors.DictCursor
#         )


# @app.route("/forms", methods=["GET", "POST"])
# def shtepi():
#     message = None

#     if request.method == "POST":
#         name = request.form.get("name")

#         conn = get_db_connection()
#         cursor = conn.cursor()

#         cursor.execute(
#             "INSERT INTO students (name) VALUES (%s)",
#             (name,)
#         )

#         conn.commit()
#         cursor.close()
#         conn.close()

#         message = "Emri u ruajt me sukses"

#     return render_template("form.html", message=message)


# # ne kete funksion i shfaqem te  gjitha vlerat e db name   domethan te databzes
# @app.route("/students")
# def students():
#     conn=get_db_connection()
#     cursor=conn.cursor()
#     cursor.execute("SELECT * FROM students")
#     students=cursor.fetchall()

#     cursor.close()
#     conn.close()

#     return render_template("students.html",students=students)

# #funksoni per editimi  e vlerave  me rekord specifik

# @app.route("/edit/<int:id>")
# def edit_student(id):
#     conn=get_db_connection()
#     cursor=conn.cursor()
#     cursor.execute("SELECT * FROM  students WHERE  id=%s",(id,))
#     student=cursor.fetchone()
#     cursor.close()
#     conn.close()
#     return  render_template("edit.html",student=student)


# #funksioni per update te vlerave me rekord specifik

# @app.route("/update/<int:id>",methods=["POST"])
# def update_student(id):
#     name=request.form.get("name")

#     conn=get_db_connection()
#     cursor=conn.cursor()
#     cursor.execute("UPDATE students SET name = %s WHERE id=%s",(name,id))
#     conn.commit()
#     cursor.close()
#     conn.close()


#     return redirect("/students")

# @app.route("/delete/<int:id>")
# def delete_students(id):
#     conn = get_db_connection()
#     cursor = conn.cursor()

#     cursor.execute(
#         "DELETE FROM students WHERE id = %s",
#         (id,)
#     )

#     conn.commit()
#     cursor.close()
#     conn.close()

#     return redirect("/students")




# @app.route("/edit/<int:id>", methods=["GET", "POST"])
# def edit_student(id):
#     conn = get_db_connection()
#     cursor = conn.cursor()

#     if request.method == "POST":
#         name = request.form.get("name")

#         cursor.execute(
#             "UPDATE students SET name = %s WHERE id = %s",
#             (name, id)
#         )
#         conn.commit()

#         cursor.close()
#         conn.close()
#         return redirect("/students")

#     # GET request
#     cursor.execute("SELECT * FROM students WHERE id = %s", (id,))
#     student = cursor.fetchone()

#     cursor.close()
#     conn.close()

#     return render_template("edit.html", student=student)








# UPLOAD_FOLDER="static/uploads"
# app.config["UPLOAD_FOLDER"]="static/uploads"



# def get_db():
#     return pymysql.connect(

#         host="localhost",
#         user="root",
#         password="",
#         database="flask"
        
#     )

# def aktivizodb():
#     conn=get_db()
#     cur=conn.cursor()
#     cur.execute("""

#     CREATE TABLE IF NOT EXISTS photos(
#     id INT AUTO_INCREMENT PRIMARY KEY,
#     image VARCHAR(255) NOT NULL            
                
            
                
#             )
# """)


#     conn.commit()
#     cur.close()
#     conn.close()
# aktivizodb()


# @app.route("/fotografia",methods=["GET","POST"])
# def fotografi():
#     if request.method =="POST":
#         image=request.files["image"]
#         filename=image.filename
    
#         image.save(os.path.join(app.config["UPLOAD_FOLDER"],filename))
#         conn=get_db()
#         cur=conn.cursor()
#         cur.execute("INSERT INTO photos (image) VALUES (%s)",(filename,))
#         conn.commit()
#         cur.close()
#         conn.close()
#         return redirect("/fotografia") 


#     conn=get_db()
#     cur=conn.cursor()
#     cur.execute("SELECT id ,image FROM photos ")
#     photos=cur.fetchall()
#     cur.close()
#     conn.close()


#     return render_template("fotografia.html", photos=photos)


# @app.route("/fotografi/delete/<int:id>", methods=["POST"])
# def delete_photo(id):
#     conn = get_db()
#     cur = conn.cursor()

#     # Gjej emrin e fotos nga databaza
#     cur.execute("SELECT image FROM photos WHERE id=%s", (id,))
#     row = cur.fetchone()

#     if row:
#         filename = row[0]

#         # Fshij rekordin nga databaza
#         cur.execute("DELETE FROM photos WHERE id=%s", (id,))
#         conn.commit()

#         # Fshij fotografinë nga folderi static/upload
#         path = os.path.join(app.config["UPLOAD_FOLDER"], filename)
#         if os.path.exists(path):
#             os.remove(path)

#     cur.close()
#     conn.close()

#     return redirect("/fotografia")


# @app.route("/fotografi/edit/<int:id>", methods=["GET", "POST"])
# def edit_photo(id):
#     conn = get_db()
#     cur = conn.cursor()

#     if request.method == "POST":

#         if "image" not in request.files:
#             return redirect("/fotografia")

#         new_image = request.files["image"]

#         if new_image.filename == "":
#             return redirect("/fotografia")

#         # Krijo emër unik (për të shmangur cache problem)
#         unique_filename = str(int(time.time())) + "_" + new_image.filename

#         # Gjej foton e vjetër
#         cur.execute("SELECT image FROM photos WHERE id=%s", (id,))
#         old = cur.fetchone()

#         if old:
#             old_filename = old[0]

#             # Ruaj foton e re
#             new_image.save(
#                 os.path.join(app.config["UPLOAD_FOLDER"], unique_filename)
#             )

#             # Update databazën
#             cur.execute(
#                 "UPDATE photos SET image=%s WHERE id=%s",
#                 (unique_filename, id)
#             )
#             conn.commit()

#             # Fshij foton e vjetër
#             old_path = os.path.join(app.config["UPLOAD_FOLDER"], old_filename)
#             if os.path.exists(old_path):
#                 os.remove(old_path)

#         cur.close()
#         conn.close()
#         return redirect("/fotografia")

#     # ---------------- GET ----------------

#     cur.execute("SELECT id, image FROM photos WHERE id=%s", (id,))
#     photo = cur.fetchone()

#     cur.close()
#     conn.close()

#     return render_template("edito.html", photo=photo)

# @app.route("/tasks/edit/<int:id>", methods=["GET","POST"])
# def edit_tasks(id):

#     if "user_id" not in session:
#         return redirect("/login")

#     user_id = session["user_id"]

#     conn = get_db()
#     cur = conn.cursor()

#     cur.execute(
#         "SELECT id,title FROM tasks WHERE id=%s AND user_id=%s",
#         (id,user_id)
#     )

#     task = cur.fetchone()

#     if task is None:
#         cur.close()
#         conn.close()
#         return "Task nuk u gjet"

#     if request.method == "POST":
#         new_title = request.form.get("title","").strip()

#         if new_title:
#             cur.execute(
#                 "UPDATE tasks SET title=%s WHERE id=%s AND user_id=%s",
#                 (new_title,id,user_id)
#             )
#             conn.commit()

#         cur.close()
#         conn.close()
#         return redirect("/tasks")

#     cur.close()
#     conn.close()

#     return render_template("tasks/edit.html", task=task)


#########################################################################




os.makedirs("images",exist_ok=True)
os.makedirs("pdfs",exist_ok=True)
os.makedirs("others",exist_ok=True)



def get_db():
    return pymysql.connect(

            host="localhost",
            user="root",
            password="",
            database="flask"
    )



def create_table():
    
        conn= get_db()
        cur=conn.cursor()
        
        cur.execute("""

    CREATE TABLE  IF NOT EXISTS files(
        id INT AUTO_INCREMENT PRIMARY KEY,
        original_name VARCHAR(255),
        stored_name VARCHAR(255),
        folder VARCHAR(20)    
      )
""")

        conn.commit()
        cur.close()
        conn.close()

create_table()




@app.route("/uploads")
def index():
     conn=get_db()
     cur=conn.cursor()
     cur.execute("SELECT id,original_name,folder FROM files ORDER BY id DESC")
     files=cur.fetchall()   # corrected
     cur.close()
     conn.close()
     return render_template("index2.html",files=files)




@app.route("/upload",methods=["POST"])
def upload():
     file=request.files["file"]   # corrected
     original_name=file.filename
     if original_name =="":
          return redirect("/uploads")   # corrected
     
      
     name=original_name.lower()

     if name.endswith(".jpg") or name.endswith(".png") or name.endswith(".jpeg"):  # corrected
        folder ="images"

     elif name.endswith(".pdf"):
        
        folder="pdfs"
     else:
        folder="others"


     stored_name =str(int(time.time()))+"_"+ original_name   # corrected
     file.save(folder + "/" + stored_name)

     conn=get_db()
     cur=conn.cursor()
     cur.execute(
         "INSERT INTO files (original_name,stored_name,folder) VALUES (%s,%s,%s)",  # corrected
         (original_name,stored_name,folder)
     )


     conn.commit()
     cur.close()
     conn.close()

     return redirect("/uploads")




@app.route("/downloads/<int:id>")   # corrected
def download(id):
    conn=get_db()
    cur=conn.cursor()
    cur.execute("SELECT original_name,stored_name,folder FROM files WHERE id=%s",(id,))
    file=cur.fetchone()
    cur.close()
    conn.close()

    if not file :
        return redirect("/uploads")
    
    original_name,stored_name,folder=file   

    return send_file(folder + "/" + stored_name,
                     as_attachment=True,
                     download_name=original_name)   



@app.route("/delete/<int:id>",methods=["POST"])
def delete(id):
    conn=get_db()
    cur=conn.cursor()
    cur.execute("SELECT stored_name, folder FROM files WHERE id=%s",(id,))
    file=cur.fetchone()



    if file:
        stored_name,folder =file
        path =folder + "/"+stored_name
        if os.path.exists(path):
            os.remove(path)

        cur.execute("DELETE FROM files WHERE id=%s",(id,))
        conn.commit()
    
    cur.close()
    conn.close()
    return redirect("/uploads")


@app.route("/edit/<int:id>")
def edit(id):
    conn = get_db()
    cur = conn.cursor()

    cur.execute("SELECT id, original_name FROM files WHERE id=%s", (id,))
    file = cur.fetchone()

    cur.close()
    conn.close()

    if not file:
        return redirect("/uploads")

    return render_template("editolti.html", file=file)

@app.route("/update/<int:id>", methods=["POST"])
def update(id):

    new_name = request.form["original_name"]

    conn = get_db()
    cur = conn.cursor()

    cur.execute("SELECT stored_name, folder FROM files WHERE id=%s", (id,))
    file = cur.fetchone()

    if not file:
        cur.close()
        conn.close()
        return redirect("/uploads")

    stored_name, folder = file

    old_path = folder + "/" + stored_name

    import os

    name, ext = os.path.splitext(stored_name)
    new_stored_name = str(int(time.time())) + "_" + new_name + ext
    new_path = folder + "/" + new_stored_name

    if os.path.exists(old_path):
        os.rename(old_path, new_path)

    cur.execute(
        "UPDATE files SET original_name=%s, stored_name=%s WHERE id=%s",
        (new_name, new_stored_name, id)
    )

    conn.commit()
    cur.close()
    conn.close()

    return redirect("/uploads")


if __name__ == "__main__":  # ekzekuton aplikacionin"
    # setup_database()
    app.run(debug=True)

