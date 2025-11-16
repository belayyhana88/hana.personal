from flask import Flask, render_template, request, redirect, url_for, flash, session
from datetime import datetime
import json
import os

app = Flask(__name__)
app.config['SECRET_KEY'] = 'hana-secret-key-change-this-2025'

# File paths
POSTS_FILE = 'posts.json'
COMMENTS_FILE = 'comments.json'


# Helper functions
def load_posts():
    if os.path.exists(POSTS_FILE):
        with open(POSTS_FILE, 'r', encoding='utf-8') as f:
            return json.load(f)
    return []


def save_posts(posts):
    with open(POSTS_FILE, 'w', encoding='utf-8') as f:
        json.dump(posts, f, indent=2, ensure_ascii=False)


def load_comments():
    if os.path.exists(COMMENTS_FILE):
        with open(COMMENTS_FILE, 'r', encoding='utf-8') as f:
            return json.load(f)
    return []


def save_comments(comments):
    with open(COMMENTS_FILE, 'w', encoding='utf-8') as f:
        json.dump(comments, f, indent=2, ensure_ascii=False)


def get_next_post_id():
    posts = load_posts()
    if not posts:
        return 1
    return max(post['id'] for post in posts) + 1


# Home Route
@app.route('/')
def home():
    posts = load_posts()
    posts = sorted(posts, key=lambda x: x['id'], reverse=True)[:3]

    # Add comment count
    all_comments = load_comments()
    for post in posts:
        post['comment_count'] = len([c for c in all_comments if c['post_id'] == post['id']])

    return render_template('index.html', posts=posts)


# Blog Routes
@app.route('/blog')
def blog():
    posts = load_posts()
    posts = sorted(posts, key=lambda x: x['id'], reverse=True)

    # Add comment count
    all_comments = load_comments()
    for post in posts:
        post['comment_count'] = len([c for c in all_comments if c['post_id'] == post['id']])

    return render_template('blog.html', posts=posts)


@app.route('/blog/<int:post_id>', methods=['GET', 'POST'])
def blog_post(post_id):
    posts = load_posts()
    post = next((p for p in posts if p['id'] == post_id), None)

    if not post:
        flash('Post not found! 💔', 'error')
        return redirect(url_for('blog'))

    # Handle comment submission
    if request.method == 'POST':
        name = request.form.get('name', '').strip()
        comment_text = request.form.get('comment', '').strip()

        if name and comment_text:
            comments = load_comments()
            new_comment = {
                'id': len(comments) + 1,
                'post_id': post_id,
                'name': name,
                'comment': comment_text,
                'date': datetime.now().strftime('%B %d, %Y at %I:%M %p')
            }
            comments.append(new_comment)
            save_comments(comments)
            flash('Comment added! 💕', 'success')
            return redirect(url_for('blog_post', post_id=post_id))
        else:
            flash('Please fill in all fields! 💕', 'error')

    # Get comments for this post
    all_comments = load_comments()
    comments = [c for c in all_comments if c['post_id'] == post_id]
    comments = sorted(comments, key=lambda x: x['id'], reverse=True)

    return render_template('post.html', post=post, comments=comments)


@app.route('/blog/<int:post_id>/like', methods=['POST'])
def like_post(post_id):
    posts = load_posts()
    for post in posts:
        if post['id'] == post_id:
            post['likes'] = post.get('likes', 0) + 1
            break
    save_posts(posts)
    flash('Thanks for the love! 💕', 'success')
    return redirect(url_for('blog_post', post_id=post_id))


# Resume Route
@app.route('/resume')
def resume():
    return render_template('resume.html')


# Contact Route
@app.route('/contact', methods=['GET', 'POST'])
def contact():
    if request.method == 'POST':
        name = request.form.get('name')
        email = request.form.get('email')
        message = request.form.get('message')

        if name and email and message:
            flash('Message sent! I\'ll get back to you soon! 💌', 'success')
            # Here you could add code to save messages or send emails
            return redirect(url_for('contact'))
        else:
            flash('Please fill all fields! 💕', 'error')

    return render_template('contact.html')


# Admin Routes
@app.route('/admin/login', methods=['GET', 'POST'])
def admin_login():
    if request.method == 'POST':
        password = request.form.get('password')
        # Change this password to your own!
        if password == 'hana2025':
            session['admin'] = True
            flash('Welcome back Hana! ✨', 'success')
            return redirect(url_for('admin_dashboard'))
        else:
            flash('Wrong password! 💔', 'error')

    return render_template('admin_login.html')


@app.route('/admin/logout')
def admin_logout():
    session.pop('admin', None)
    flash('Logged out! See you soon! 👋', 'success')
    return redirect(url_for('home'))


@app.route('/admin')
def admin_dashboard():
    if 'admin' not in session:
        return redirect(url_for('admin_login'))

    posts = load_posts()
    posts = sorted(posts, key=lambda x: x['id'], reverse=True)

    # Add comment count
    all_comments = load_comments()
    for post in posts:
        post['comment_count'] = len([c for c in all_comments if c['post_id'] == post['id']])

    return render_template('admin_dashboard.html', posts=posts)


@app.route('/admin/new', methods=['GET', 'POST'])
def admin_new_post():
    if 'admin' not in session:
        return redirect(url_for('admin_login'))

    if request.method == 'POST':
        title = request.form.get('title', '').strip()
        content = request.form.get('content', '').strip()
        preview = request.form.get('preview', '').strip()

        if title and content and preview:
            posts = load_posts()
            new_post = {
                'id': get_next_post_id(),
                'title': title,
                'content': content,
                'preview': preview,
                'date': datetime.now().strftime('%B %d, %Y'),
                'likes': 0
            }
            posts.append(new_post)
            save_posts(posts)
            flash('Post published! 🎉', 'success')
            return redirect(url_for('admin_dashboard'))
        else:
            flash('Please fill all fields! 💕', 'error')

    return render_template('admin_new_post.html')


@app.route('/admin/edit/<int:post_id>', methods=['GET', 'POST'])
def admin_edit_post(post_id):
    if 'admin' not in session:
        return redirect(url_for('admin_login'))

    posts = load_posts()
    post = next((p for p in posts if p['id'] == post_id), None)

    if not post:
        flash('Post not found! 💔', 'error')
        return redirect(url_for('admin_dashboard'))

    if request.method == 'POST':
        post['title'] = request.form.get('title', '').strip()
        post['content'] = request.form.get('content', '').strip()
        post['preview'] = request.form.get('preview', '').strip()
        save_posts(posts)
        flash('Post updated! ✨', 'success')
        return redirect(url_for('admin_dashboard'))

    return render_template('admin_edit_post.html', post=post)


@app.route('/admin/delete/<int:post_id>')
def admin_delete_post(post_id):
    if 'admin' not in session:
        return redirect(url_for('admin_login'))

    posts = load_posts()
    posts = [p for p in posts if p['id'] != post_id]
    save_posts(posts)

    # Also delete comments for this post
    comments = load_comments()
    comments = [c for c in comments if c['post_id'] != post_id]
    save_comments(comments)

    flash('Post deleted! 🗑️', 'success')
    return redirect(url_for('admin_dashboard'))


if __name__ == '__main__':
    app.run(debug=True)