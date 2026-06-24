from flask import Flask, render_template, request, redirect, url_for
from flask_sqlalchemy import SQLAlchemy
import os
app = Flask(__name__)
basedir = os.path.abspath(os.path.dirname(__file__))
app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///' + os.path.join(basedir, 'tasks.db')
app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False
db = SQLAlchemy(app)

class Task(db.Model):
	id = db.Column(db.Integer, primary_key=True)
	title = db.Column(db.String(200), nullable=False)
	done = db.Column(db.Boolean, default=False)

@app.route('/', methods=['GET', 'POST'])
def index():
	if request.method == 'POST':
		title = request.form.get('title', '').strip()
		if title:
			t = Task(title=title)
			db.session.add(t)
			db.session.commit()
		return redirect(url_for('index'))
	tasks = Task.query.order_by(Task.id.desc()).all()
	return render_template('index.html', tasks=tasks)

@app.route('/toggle/<int:task_id>')
def toggle(task_id):
	t = Task.query.get_or_404(task_id)
	t.done = not t.done
	db.session.commit()
	return redirect(url_for('index'))

@app.route('/delete/<int:task_id>')
def delete(task_id):
	t = Task.query.get_or_404(task_id)
	db.session.delete(t)
	db.session.commit()
	return redirect(url_for('index'))

@app.route('/edit/<int:task_id>', methods=['GET', 'POST'])
def edit(task_id):
	t = Task.query.get_or_404(task_id)
	if request.method == 'POST':
		title = request.form.get('title', '').strip()
		if title:
			t.title = title
			db.session.commit()
			return redirect(url_for('index'))
	return render_template('edit.html', task=t)

@app.route('/greet')
@app.route('/greet/<name>')
def greet(name=None):
	if name:
		return f'Hello, {name}!'
	return 'Greetings from Flask!'

if __name__ == '__main__':
	with app.app_context():
		db.create_all()
	app.run(debug=True, use_reloader=False)

