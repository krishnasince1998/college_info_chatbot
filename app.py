from flask import Flask, render_template, request, jsonify

app = Flask(__name__)

# Mock data for fees, courses, subjects, faculties, and admission lists
fees = {
    'b.com.': 7000,
    'b.b.i.': 8000,
    'b.m.s.': 9000,
    'b.a.f.': 10000,
    'b.sc.i.t.': 26000,
    'm.com.(management group)': 28000,
    'm.com.(accountancy group)': 37000,
    'm.sc.i.t.': 38000,
    'm.phil.': 40000,
    'ph.d.': 45000,
}

courses = {
    'b.com.': ['Commerce', '3 years'],
    'b.b.i.': ['Banking & Insurance', '3 years'],
    'b.m.s.': ['Management Studies', '3 years'],
    'b.a.f.': ['Accounting & Finance', '3 years'],
    'b.sc.i.t.': ['Information Technology', '3 years'],
    'm.com.(management group)': ['Management', '2 years'],
    'm.com.(accountancy group)': ['Accountancy', '2 years'],
    'm.sc.i.t.': ['Information Technology', '2 years'],
    'm.phil.': ['Philosophy', '2 years'],
    'ph.d.': ['Doctorate', '3-5 years'],
}

subjects = {
    'b.com.': ['https://dtss.sanskarsarjan.org/wp-content/uploads/2021/07/6.-B.Com_.-Hons-FINAL-Univ-and-UGC.pdf'],
    'b.b.i.': ['https://dtss.sanskarsarjan.org/wp-content/uploads/2021/07/4.-BBI-NEW-1-TO-6.pdf'],
    'b.m.s.': ['https://dtss.sanskarsarjan.org/wp-content/uploads/2021/07/4.-BMS-1-to-6.pdf'],
    'b.a.f.': ['https://dtss.sanskarsarjan.org/wp-content/uploads/2021/07/4.-BAF-1-to-6.pdf'],
    'b.sc.i.t.': ['https://dtss.sanskarsarjan.org/wp-content/uploads/2021/07/4.-B.Sc_.I.T.2021-2022-All-Sem.pdf'],
    'm.com.(management group)': ['Organizational Behavior', 'Management Accounting', 'Business Environment'],
    'm.com.(accountancy group)': ['Advanced Accounting', 'Taxation', 'Auditing'],
    'm.sc.i.t.': ['Advanced Programming', 'Data Analytics', 'Machine Learning'],
    'm.phil.': ['Research Methodology', 'Thesis Writing', 'Philosophical Thought'],
    'ph.d.': ['Dissertation', 'Research Methods', 'Field Work'],
}

faculties = {
    'b.com.': ['Dr. John Doe (10 years)', 'Prof. Jane Smith (8 years)', 'Dr. Michael Brown (5 years)'],
    'b.b.i.': ['Prof. Emily Davis (12 years)', 'Dr. Robert Wilson (7 years)', 'Prof. Sarah Johnson (6 years)'],
    'b.m.s.': ['Dr. David Clark (15 years)', 'Prof. Linda Martinez (9 years)', 'Dr. James Anderson (4 years)'],
    'b.a.f.': ['Prof. Jennifer White (11 years)', 'Dr. Richard Garcia (6 years)', 'Prof. Mary Thomas (3 years)'],
    'b.sc.i.t.': ['Dr. Christopher Lee (14 years)', 'Prof. Kimberly Turner (8 years)', 'Dr. William Moore (5 years)'],
    'm.com.(management group)': ['Prof. Andrew Robinson (20 years)', 'Dr. Samantha Harris (12 years)', 'Prof. Charles Walker (9 years)'],
    'm.com.(accountancy group)': ['Dr. Patricia Young (18 years)', 'Prof. Matthew Hall (10 years)', 'Dr. Laura Baker (7 years)'],
    'm.sc.i.t.': ['Prof. Daniel Green (16 years)', 'Dr. Melissa King (11 years)', 'Prof. Anthony Martinez (6 years)'],
    'm.phil.': ['Dr. Elizabeth Clark (13 years)', 'Prof. Benjamin Hill (9 years)', 'Dr. Sandra King (4 years)'],
    'ph.d.': ['Prof. Christopher Davis (25 years)', 'Dr. Amanda White (15 years)', 'Prof. George Wilson (8 years)'],
}

admission_list = {
    'b.com.': ['Admission List for B.Com. 2024-2025: Admission Open'],
    'b.b.i.': ['Admission List for B.B.I. 2024-2025: Admission Open'],
    'b.m.s.': ['Admission List for B.M.S. 2024-2025: Admission Open'],
    'b.a.f.': ['Admission List for B.A.F. 2024-2025: Admission Open'],
    'b.sc.i.t.': ['Admission List for B.Sc. I.T. 2024-2025: Admission Open'],
    'm.com.(management group)': ['Admission List for M.Com. (Management Group) 2024-2025: Admission Open'],
    'm.com.(accountancy group)': ['Admission List for M.Com. (Accountancy Group) 2024-2025: Admission Open'],
    'm.sc.i.t.': ['Admission List for M.Sc. I.T. 2024-2025: Admission Open'],
    'm.phil.': ['Admission List for M.Phil. 2024-2025: Admission Open'],
    'ph.d.': ['Admission List for Ph.D. 2024-2025: Admission Open'],
}

@app.route('/')
def index():
    return render_template('index.html')

@app.route('/chat', methods=['POST'])
def chat():
    user_message = request.json['message'].strip().lower()
    bot_response = generate_bot_response(user_message)
    return jsonify({'response': bot_response['response'], 'details': bot_response.get('details', '')})

@app.route('/admission-list', methods=['POST'])
def admission_list_route():
    selected_course = request.json['course'].strip().lower()
    if selected_course in admission_list:
        return jsonify({'response': admission_list[selected_course]})
    else:
        return jsonify({'response': 'Admission list not available for the selected course.'})

def generate_bot_response(message):
    if message == 'fees':
        return {'response': 'Here are the fees:', 'details': format_fees()}
    elif message == 'courses':
        return {'response': 'Here are the courses:', 'details': format_courses()}
    elif message == 'subjects':
        return {'response': 'Please select a course to view subjects.'}
    elif message == 'faculties':
        return {'response': 'Please select a course to view faculties.'}
    elif message == 'admission-list':
        return {'response': 'Please select a course to view admission list.'}
    elif message in courses.keys():
        return {'response': f'Here are the subjects for {message}:', 'details': format_subjects(message)}
    elif message in faculties.keys():
        return {'response': f'Here are the faculties for {message}:', 'details': format_faculties(message)}
    else:
        return {'response': 'I did not understand that request.', 'details': ''}

def format_fees():
    formatted_fees = ''
    for course, fee in fees.items():
        formatted_fees += f'{course.upper()}: ₹{fee}<br>'
    return formatted_fees

def format_courses():
    formatted_courses = ''
    for course, details in courses.items():
        formatted_courses += f'{course.upper()}: {details[0]}, Duration: {details[1]}<br>'
    return formatted_courses

def format_subjects(course):
    formatted_subjects = ''
    if course in subjects:
        for subject in subjects[course]:
            formatted_subjects += f'{subject}<br>'
    return formatted_subjects

def format_faculties(course):
    formatted_faculties = ''
    if course in faculties:
        for faculty in faculties[course]:
            formatted_faculties += f'{faculty}<br>'
    return formatted_faculties

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=54321, debug=True)

