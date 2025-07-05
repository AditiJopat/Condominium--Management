from flask import Flask, render_template, request, redirect, url_for, session,flash
from flask_mysqldb import MySQL
from flask import send_from_directory
import mysql.connector
import os
from werkzeug.utils import secure_filename

app = Flask(__name__)

# Secret key for session management
app.secret_key = 'your-secret-key'

# MySQL configurations
app.config['MYSQL_HOST'] = 'localhost'
app.config['MYSQL_USER'] = 'root'
app.config['MYSQL_PASSWORD'] = 'Info@123'
app.config['MYSQL_DB'] = 'athashri'

app.config['UPLOAD_FOLDER'] = os.path.join(os.getcwd(), 'uploads')

mysql = MySQL(app)

# Function to increment and fetch the hit count
def increment_and_get_hit_count(page_name):
    # Establish connection using MySQL library
    conn = mysql.connect
    cursor = conn.cursor()
        

    # Increment the hit count
    cursor.execute("""
        INSERT INTO HitCounter (page_name, hit_count)
        VALUES (%s, 1)
        ON DUPLICATE KEY UPDATE hit_count = hit_count + 1
    """, (page_name,))
    
    # Fetch the updated count
    cursor.execute("SELECT hit_count FROM HitCounter WHERE page_name = %s", (page_name,))
    hit_count = cursor.fetchone()[0]

    conn.commit()
    cursor.close()
    return hit_count
@app.route("/")
def default():
    return redirect(url_for('home'))
 
@app.route("/home")
def home():
    # Increment the hit count
    hit_count = increment_and_get_hit_count("home")

    # Fetch event details to display as notifications
    conn = mysql.connection
    cursor = conn.cursor()
    cursor.execute(
        "SELECT event_name, event_date, event_time, description FROM events ORDER BY event_date LIMIT 5"
    )
    events = cursor.fetchall()
    cursor.close()

    # Pass events to the template
    return render_template("home.html", hit_count=hit_count, events=events)

@app.route('/about')
def about():
    return render_template('aboutus.html')  # About page

@app.route('/gallery')
def gallery():
    return render_template('gallery.html')  # Gallery page

@app.route('/gym')
def gym():
    return render_template('gymm.html')  # Gym page

@app.route('/swim')
def swim():
    return render_template('swimming.html')  # Swimming page

@app.route('/cult')
def cult():
    return render_template('cultural.html')  # Cultural page

@app.route('/game')
def game():
    return render_template('sports.html')  # Sports page

@app.route('/aboutus')
def aboutus():
    return render_template('aboutus.html')  # Sports page

@app.route('/features')
def features():
    return render_template('features.html')  # Sports page

@app.route('/contact')
def contact():
    return render_template('contact.html')  # Sports page

@app.route('/newsletter')
def newsletter():
    return render_template('newsletter.html')

@app.route('/feedback', methods=['GET', 'POST'])
def feedback():
    if request.method == 'POST':
        # Extract form data
        name = request.form.get('name')
        email = request.form.get('email')
        feedback_text = request.form.get('feedback')
        attachment = request.files.get('attachment')
        
        # Save the attachment if provided
        attachment_filename = None
        if attachment and attachment.filename:
            allowed_extensions = {'jpg', 'png', 'pdf', 'docx'}
            if '.' in attachment.filename and attachment.filename.rsplit('.', 1)[1].lower() in allowed_extensions:
                attachment_filename = secure_filename(attachment.filename)
                attachment_path = os.path.join(app.config['UPLOAD_FOLDER'], attachment_filename)
                os.makedirs(app.config['UPLOAD_FOLDER'], exist_ok=True)
                try:
                    attachment.save(attachment_path)
                    print(f"File saved to {attachment_path}")  # Debugging log
                except Exception as e:
                    print(f"Error saving file: {e}")
            else:
                print("Unsupported file type uploaded.")
        
        # Insert feedback into the database
        conn = mysql.connection
        cursor = conn.cursor()
        try:
            if attachment_filename:
                cursor.execute(
                    "INSERT INTO feedback (name, emailid, feedback, attachment) VALUES (%s, %s, %s, %s)",
                    (name, email, feedback_text, attachment_filename)
                )
            else:
                cursor.execute(
                    "INSERT INTO feedback (name, emailid, feedback) VALUES (%s, %s, %s)",
                    (name, email, feedback_text)
                )
            conn.commit()
        except Exception as e:
            print(f"Error inserting feedback into database: {e}")
            conn.rollback()
        finally:
            cursor.close()

        # Redirect or render a success message
        return redirect(url_for('feedback'))
    
    # Render the feedback form for GET request
    return render_template('feedback_form.html')

@app.route('/uploads/<filename>')
def uploaded_file(filename):
    return send_from_directory(app.config['UPLOAD_FOLDER'], filename)

@app.route('/view-feedback')
def view_feedback():
    conn = mysql.connection
    cursor = conn.cursor()
    cursor.execute("SELECT name, emailid AS email, feedback, attachment FROM feedback")
    feedback_entries = cursor.fetchall()
    cursor.close()

    return render_template('feedbacklist.html', feedback_entries=feedback_entries)

@app.route('/main')
def main():
    return render_template('main.html') 

@app.route('/login', methods=['GET', 'POST'])
def login():
    error = None
    if request.method == 'POST':
        userid = request.form['userid']
        password = request.form['password']
        cur = mysql.connection.cursor()
        cur.execute("SELECT * FROM login WHERE userid = %s AND password = %s", (userid, password))
        account = cur.fetchone()
        cur.close()

        if account:
            session['loggedin'] = True
            session['userid'] = account[1]
            position = account[3]  # Ensure this corresponds to the 'position' column index
            
            # Debugging: Print the retrieved position
            print(f"User Position: {position}")

            # Redirect based on the position
            if position == 'tenant':
                return redirect(url_for('tenant'))
            elif position == 'admin':
                return redirect(url_for('admin'))
            elif position == 'owner':
                return redirect(url_for('owner'))
            elif position == 'resident manager':
                return redirect(url_for('resman'))
            elif position == 'Cultural secretary':
                return redirect(url_for('cultsec'))
            else:
                error = "Invalid position. Please contact the administrator."
        else:
            error = "Invalid username or password. Please try again."
    return render_template('login.html', error=error)

@app.route('/tenant')
def tenant():
    if 'loggedin' in session:
        return render_template('tenant.html')
    return redirect(url_for('login'))

@app.route('/admin')
def admin():
    if 'loggedin' in session:
        conn = mysql.connection
        cursor = conn.cursor()
        cursor.execute("SELECT name, emailid, feedback, attachment FROM feedback")
        feedback_entries = cursor.fetchall()
        cursor.close()

        return render_template('admin.html', feedback_entries=feedback_entries, enumerate=enumerate)
    return redirect(url_for('login'))


@app.route('/resman')
def resman():
    if 'loggedin' in session:
        return render_template('resman.html')
    return redirect(url_for('login'))

@app.route('/owner')
def owner():
    if 'loggedin' in session:
        return render_template('owner.html')
    return redirect(url_for('login'))

@app.route('/cultsec', methods=['GET', 'POST'])
def cultsec():
    if 'loggedin' in session:
        if request.method == 'POST':
            # Get event details from the form
            event_name = request.form['event_name']
            event_date = request.form['event_date']
            event_time = request.form['event_time']
            description = request.form['description']
            venue = request.form['venue']
            
            # Insert event into the database
            conn = mysql.connection
            cursor = conn.cursor()
            cursor.execute(
                "INSERT INTO events (event_name, event_date, event_time,venue, description) VALUES ( %s, %s,%s, %s, %s)",
                (event_name, event_date, event_time, venue,description)
            )
            conn.commit()
            cursor.close()

            # Confirm event creation
          
        
        return render_template('cultsec.html')  # Event creation form
    return redirect(url_for('login'))

@app.route('/logout')
def logout():
    session.clear()
    return redirect(url_for('login'))

if __name__ == "__main__":
    app.run(debug=True)