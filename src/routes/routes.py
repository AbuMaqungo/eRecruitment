from flask import Blueprint, render_template, request, flash, redirect, url_for, jsonify, current_app
from flask_login import LoginManager, login_user, logout_user, login_required, current_user
from src.models import JobPost, Application, User, db
from src.utils.email_service import send_application_confirmation
from datetime import datetime, timedelta
import uuid

# Setup Flask-Login
login_manager = LoginManager()

@login_manager.user_loader
def load_user(user_id):
    return User.query.get(int(user_id))

# Applicant blueprint
applicant_bp = Blueprint('applicant', __name__)

@applicant_bp.route('/')
def index():
    job_posts = JobPost.query.filter_by(is_active=True).filter(JobPost.closing_date >= datetime.now()).all()
    return render_template('applicant/index.html', job_posts=job_posts)

@applicant_bp.route('/select-post', methods=['GET', 'POST'])
def select_post():
    if request.method == 'POST':
        selected_post_id = request.form.get('post_id')
        if selected_post_id:
            return redirect(url_for('applicant.application_form', post_id=selected_post_id))
        else:
            flash('Please select a job post to apply for', 'error')
    
    job_posts = JobPost.query.filter_by(is_active=True).filter(JobPost.closing_date >= datetime.now()).all()
    return render_template('applicant/select_post.html', job_posts=job_posts)

@applicant_bp.route('/application-form/<int:post_id>', methods=['GET', 'POST'])
def application_form(post_id):
    job_post = JobPost.query.get_or_404(post_id)
    
    if request.method == 'POST':
        try:
            first_name = request.form.get('first_name', '').strip()
            last_name = request.form.get('last_name', '').strip()
            email = request.form.get('email', '').strip()
            phone = request.form.get('phone', '').strip()
            id_number = request.form.get('id_number', '').strip()
            
            if not all([first_name, last_name, email]):
                flash('Please fill in all required fields', 'error')
                return render_template('applicant/application_form.html', job_post=job_post)
            
            application = Application(
                first_name=first_name,
                last_name=last_name,
                email=email,
                phone=phone,
                id_number=id_number,
                job_post_id=post_id
            )
            
            db.session.add(application)
            db.session.commit()
            
            if send_application_confirmation(application):
                flash('Application submitted successfully! Confirmation email sent.', 'success')
            else:
                flash('Application submitted successfully! But email confirmation failed.', 'warning')
            
            return redirect(url_for('applicant.confirmation', ref_number=application.ref_number))
            
        except Exception as e:
            db.session.rollback()
            flash('Error submitting application. Please try again.', 'error')
            print(f"Application error: {e}")
    
    return render_template('applicant/application_form.html', job_post=job_post)

@applicant_bp.route('/confirmation/<ref_number>')
def confirmation(ref_number):
    application = Application.query.filter_by(ref_number=ref_number).first_or_404()
    return render_template('applicant/confirmation.html', application=application)

# Management blueprint
management_bp = Blueprint('management', __name__)
login_manager.login_view = 'management.login'

@management_bp.route('/login', methods=['GET', 'POST'])
def login():
    if request.method == 'POST':
        username = request.form.get('username')
        password = request.form.get('password')
        
        user = User.query.filter_by(username=username).first()
        
        if user and user.check_password(password) and user.is_active:
            login_user(user)
            flash('Login successful!', 'success')
            return redirect(url_for('management.dashboard'))
        else:
            flash('Invalid username or password', 'error')
    
    return render_template('management/login.html')

@management_bp.route('/logout')
@login_required
def logout():
    logout_user()
    flash('You have been logged out.', 'info')
    return redirect(url_for('management.login'))

@management_bp.route('/')
@login_required
def dashboard():
    # Get statistics
    stats = {
        'total_applications': Application.query.count(),
        'active_jobs': JobPost.query.filter_by(is_active=True).count(),
        'today_applications': Application.query.filter(
            Application.date_submitted >= datetime.now().date()
        ).count(),
        'pending_review': Application.query.filter_by(status='Submitted').count()
    }
    
    recent_applications = Application.query.order_by(
        Application.date_submitted.desc()
    ).limit(10).all()
    
    return render_template('management/dashboard.html', 
                         stats=stats, 
                         recent_applications=recent_applications,
                         now=datetime.now())

@management_bp.route('/applications')
@login_required
def view_applications():
    applications = Application.query.order_by(Application.date_submitted.desc()).all()
    return render_template('management/view_applications.html', applications=applications)

@management_bp.route('/application/<int:application_id>')
@login_required
def view_application(application_id):
    application = Application.query.get_or_404(application_id)
    return render_template('management/view_application.html', application=application)

@management_bp.route('/application/<int:application_id>/update-status', methods=['POST'])
@login_required
def update_application_status(application_id):
    application = Application.query.get_or_404(application_id)
    new_status = request.form.get('status')
    
    if new_status in ['Submitted', 'Reviewed', 'Rejected', 'Shortlisted', 'Hired']:
        application.status = new_status
        db.session.commit()
        flash(f'Application status updated to {new_status}', 'success')
    else:
        flash('Invalid status', 'error')
    
    return redirect(url_for('management.view_application', application_id=application_id))

@management_bp.route('/job-posts')
@login_required
def manage_posts():
    job_posts = JobPost.query.order_by(JobPost.date_created.desc()).all()
    return render_template('management/manage_posts.html', job_posts=job_posts)

@management_bp.route('/job-post/create', methods=['GET', 'POST'])
@login_required
def create_job_post():
    if request.method == 'POST':
        try:
            title = request.form.get('title')
            description = request.form.get('description')
            requirements = request.form.get('requirements')
            department = request.form.get('department')
            closing_date = datetime.strptime(request.form.get('closing_date'), '%Y-%m-%d')
            
            job_post = JobPost(
                title=title,
                description=description,
                requirements=requirements,
                department=department,
                closing_date=closing_date
            )
            
            db.session.add(job_post)
            db.session.commit()
            
            flash('Job post created successfully!', 'success')
            return redirect(url_for('management.manage_posts'))
            
        except Exception as e:
            db.session.rollback()
            flash('Error creating job post: ' + str(e), 'error')
    
    return render_template('management/create_job_post.html')

@management_bp.route('/job-post/<int:post_id>/edit', methods=['GET', 'POST'])
@login_required
def edit_job_post(post_id):
    job_post = JobPost.query.get_or_404(post_id)
    
    if request.method == 'POST':
        try:
            job_post.title = request.form.get('title')
            job_post.description = request.form.get('description')
            job_post.requirements = request.form.get('requirements')
            job_post.department = request.form.get('department')
            job_post.closing_date = datetime.strptime(request.form.get('closing_date'), '%Y-%m-%d')
            job_post.is_active = 'is_active' in request.form
            
            db.session.commit()
            flash('Job post updated successfully!', 'success')
            return redirect(url_for('management.manage_posts'))
            
        except Exception as e:
            db.session.rollback()
            flash('Error updating job post: ' + str(e), 'error')
    
    return render_template('management/edit_job_post.html', job_post=job_post)

@management_bp.route('/job-post/<int:post_id>/delete', methods=['POST'])
@login_required
def delete_job_post(post_id):
    job_post = JobPost.query.get_or_404(post_id)
    
    try:
        db.session.delete(job_post)
        db.session.commit()
        flash('Job post deleted successfully!', 'success')
    except Exception as e:
        db.session.rollback()
        flash('Error deleting job post: ' + str(e), 'error')
    
    return redirect(url_for('management.manage_posts'))

# Admin-only routes
@management_bp.route('/users')
@login_required
def manage_users():
    if not current_user.is_admin():
        flash('Access denied. Admin privileges required.', 'error')
        return redirect(url_for('management.dashboard'))
    
    users = User.query.order_by(User.date_created.desc()).all()
    return render_template('management/manage_users.html', users=users)

@management_bp.route('/user/create', methods=['GET', 'POST'])
@login_required
def create_user():
    if not current_user.is_admin():
        flash('Access denied. Admin privileges required.', 'error')
        return redirect(url_for('management.dashboard'))
    
    if request.method == 'POST':
        try:
            username = request.form.get('username')
            email = request.form.get('email')
            password = request.form.get('password')
            role = request.form.get('role')
            
            user = User(username=username, email=email, role=role)
            user.set_password(password)
            
            db.session.add(user)
            db.session.commit()
            
            flash('User created successfully!', 'success')
            return redirect(url_for('management.manage_users'))
            
        except Exception as e:
            db.session.rollback()
            flash('Error creating user: ' + str(e), 'error')
    
    return render_template('management/create_user.html')

@management_bp.route('/api/dashboard-stats')
@login_required
def api_dashboard_stats():
    stats = {
        'total_applications': Application.query.count(),
        'active_jobs': JobPost.query.filter_by(is_active=True).count(),
        'today_applications': Application.query.filter(
            Application.date_submitted >= datetime.now().date()
        ).count(),
        'pending_review': Application.query.filter_by(status='Submitted').count()
    }
    return jsonify(stats)