from flask import Flask, render_template, request, send_file, jsonify
import pandas as pd
import os
from werkzeug.utils import secure_filename

app = Flask(__name__)
app.config['UPLOAD_FOLDER'] = 'uploads'
app.config['MAX_CONTENT_LENGTH'] = 16 * 1024 * 1024  # 16MB max file size
app.config['ALLOWED_EXTENSIONS'] = {'xlsx', 'xls', 'csv'}

# Create uploads folder if it doesn't exist
os.makedirs(app.config['UPLOAD_FOLDER'], exist_ok=True)

def check_file_extension(filename):
    return '.' in filename and filename.rsplit('.', 1)[1].lower() in app.config['ALLOWED_EXTENSIONS']

@app.route('/')
def index():
    return render_template('index.html')

@app.route('/upload', methods=['POST'])
def upload_file():
    if 'file' not in request.files:
        return jsonify({'error': 'No file provided'}), 400
    
    uploaded_file = request.files['file']
    if uploaded_file.filename == '':
        return jsonify({'error': 'Empty filename'}), 400
    
    if uploaded_file and check_file_extension(uploaded_file.filename):
        filename = secure_filename(uploaded_file.filename)
        filepath = os.path.join(app.config['UPLOAD_FOLDER'], filename)
        uploaded_file.save(filepath)
        
        try:
            # Read file to get column information with optimized settings
            if filename.endswith('.csv'):
                data = pd.read_csv(filepath, low_memory=False, nrows=1000)  # Sample for speed
            else:
                data = pd.read_excel(filepath, engine='openpyxl', nrows=1000)  # Sample for speed
            
            columns = data.columns.tolist()
            
            # Get actual row count efficiently
            if filename.endswith('.csv'):
                with open(filepath, 'r', encoding='utf-8') as f:
                    row_count = sum(1 for _ in f) - 1  # Subtract header
            else:
                full_data = pd.read_excel(filepath, engine='openpyxl')
                row_count = len(full_data)
            
            return jsonify({
                'success': True,
                'filename': filename,
                'columns': columns,
                'row_count': row_count
            })
        except Exception as e:
            return jsonify({'error': f'Error reading file: {str(e)}'}), 400
    
    return jsonify({'error': 'Invalid file type. Please upload .xlsx, .xls, or .csv file'}), 400

@app.route('/remove_duplicates', methods=['POST'])
def remove_duplicates():
    data = request.json
    filename = data.get('filename')
    
    filepath = os.path.join(app.config['UPLOAD_FOLDER'], filename)
    
    try:
        # Read the file with optimized settings
        if filename.endswith('.csv'):
            df = pd.read_csv(filepath, low_memory=False)
        else:
            df = pd.read_excel(filepath, engine='openpyxl')
        
        original_count = len(df)
        # Remove duplicates efficiently keeping first occurrence
        df = df.drop_duplicates(keep='first')
        new_count = len(df)
        
        # Save the processed file with optimized settings
        output_filename = f"no_duplicates_{filename}"
        output_path = os.path.join(app.config['UPLOAD_FOLDER'], output_filename)
        
        if filename.endswith('.csv'):
            df.to_csv(output_path, index=False)
        else:
            with pd.ExcelWriter(output_path, engine='openpyxl') as writer:
                df.to_excel(writer, index=False)
        
        return jsonify({
            'success': True,
            'filename': output_filename,
            'removed': original_count - new_count,
            'remaining': new_count
        })
    except Exception as e:
        return jsonify({'error': str(e)}), 400

@app.route('/distribute_rows', methods=['POST'])
def distribute_rows():
    data = request.json
    filename = data.get('filename')
    user_names = data.get('names', [])
    
    if len(user_names) < 2:
        return jsonify({'error': 'Please provide at least 2 names'}), 400
    
    filepath = os.path.join(app.config['UPLOAD_FOLDER'], filename)
    
    try:
        # Read the file with optimized settings
        if filename.endswith('.csv'):
            df = pd.read_csv(filepath, low_memory=False)
        else:
            df = pd.read_excel(filepath, engine='openpyxl')
        
        # Distribute rows equally using vectorized operation
        df['Assigned to'] = [user_names[i % len(user_names)] for i in range(len(df))]
        
        # Save the processed file with optimized settings
        output_filename = f"distributed_{filename}"
        output_path = os.path.join(app.config['UPLOAD_FOLDER'], output_filename)
        
        if filename.endswith('.csv'):
            df.to_csv(output_path, index=False)
        else:
            with pd.ExcelWriter(output_path, engine='openpyxl') as writer:
                df.to_excel(writer, index=False)
        
        return jsonify({
            'success': True,
            'filename': output_filename
        })
    except Exception as e:
        return jsonify({'error': str(e)}), 400

@app.route('/trim_spaces', methods=['POST'])
def trim_spaces():
    data = request.json
    filename = data.get('filename')
    
    filepath = os.path.join(app.config['UPLOAD_FOLDER'], filename)
    
    try:
        # Read the file
        if filename.endswith('.csv'):
            df = pd.read_csv(filepath)
        else:
            df = pd.read_excel(filepath)
        
        # Trim spaces from all string columns
        df = df.applymap(lambda x: x.strip() if isinstance(x, str) else x)
        
        # Save the processed file
        output_filename = f"trimmed_{filename}"
        output_path = os.path.join(app.config['UPLOAD_FOLDER'], output_filename)
        
        if filename.endswith('.csv'):
            df.to_csv(output_path, index=False)
        else:
            df.to_excel(output_path, index=False)
        
        return jsonify({
            'success': True,
            'filename': output_filename
        })
    except Exception as e:
        return jsonify({'error': str(e)}), 400

@app.route('/sort_data', methods=['POST'])
def sort_data():
    data = request.json
    filename = data.get('filename')
    sort_column = data.get('column')
    ascending = data.get('ascending', True)
    
    filepath = os.path.join(app.config['UPLOAD_FOLDER'], filename)
    
    try:
        # Read the file
        if filename.endswith('.csv'):
            df = pd.read_csv(filepath)
        else:
            df = pd.read_excel(filepath)
        
        # Sort data by selected column
        df = df.sort_values(by=sort_column, ascending=ascending)
        
        # Save the processed file
        output_filename = f"sorted_{filename}"
        output_path = os.path.join(app.config['UPLOAD_FOLDER'], output_filename)
        
        if filename.endswith('.csv'):
            df.to_csv(output_path, index=False)
        else:
            df.to_excel(output_path, index=False)
        
        return jsonify({
            'success': True,
            'filename': output_filename
        })
    except Exception as e:
        return jsonify({'error': str(e)}), 400

@app.route('/filter_data', methods=['POST'])
def filter_data():
    data = request.json
    filename = data.get('filename')
    filter_column = data.get('column')
    filter_value = data.get('value')
    
    filepath = os.path.join(app.config['UPLOAD_FOLDER'], filename)
    
    try:
        if filename.endswith('.csv'):
            df = pd.read_csv(filepath)
        else:
            df = pd.read_excel(filepath)
        
        # Filter rows containing the value
        df_filtered = df[df[filter_column].astype(str).str.contains(filter_value, case=False, na=False)]
        
        output_filename = f"filtered_{filename}"
        output_path = os.path.join(app.config['UPLOAD_FOLDER'], output_filename)
        
        if filename.endswith('.csv'):
            df_filtered.to_csv(output_path, index=False)
        else:
            df_filtered.to_excel(output_path, index=False)
        
        return jsonify({
            'success': True,
            'filename': output_filename,
            'total_rows': len(df),
            'filtered_rows': len(df_filtered)
        })
    except Exception as e:
        return jsonify({'error': str(e)}), 400

@app.route('/remove_empty_rows', methods=['POST'])
def remove_empty_rows():
    data = request.json
    filename = data.get('filename')
    
    filepath = os.path.join(app.config['UPLOAD_FOLDER'], filename)
    
    try:
        if filename.endswith('.csv'):
            df = pd.read_csv(filepath)
        else:
            df = pd.read_excel(filepath)
        
        original_count = len(df)
        df = df.dropna(how='all')  # Remove rows where all values are NaN
        new_count = len(df)
        
        output_filename = f"cleaned_{filename}"
        output_path = os.path.join(app.config['UPLOAD_FOLDER'], output_filename)
        
        if filename.endswith('.csv'):
            df.to_csv(output_path, index=False)
        else:
            df.to_excel(output_path, index=False)
        
        return jsonify({
            'success': True,
            'filename': output_filename,
            'removed': original_count - new_count,
            'remaining': new_count
        })
    except Exception as e:
        return jsonify({'error': str(e)}), 400

@app.route('/merge_columns', methods=['POST'])
def merge_columns():
    data = request.json
    filename = data.get('filename')
    columns = data.get('columns', [])
    new_column_name = data.get('new_column_name', 'Merged')
    separator = data.get('separator', ' ')
    
    filepath = os.path.join(app.config['UPLOAD_FOLDER'], filename)
    
    try:
        if filename.endswith('.csv'):
            df = pd.read_csv(filepath)
        else:
            df = pd.read_excel(filepath)
        
        # Merge selected columns
        df[new_column_name] = df[columns].astype(str).agg(separator.join, axis=1)
        
        output_filename = f"merged_{filename}"
        output_path = os.path.join(app.config['UPLOAD_FOLDER'], output_filename)
        
        if filename.endswith('.csv'):
            df.to_csv(output_path, index=False)
        else:
            df.to_excel(output_path, index=False)
        
        return jsonify({
            'success': True,
            'filename': output_filename
        })
    except Exception as e:
        return jsonify({'error': str(e)}), 400

@app.route('/add_column', methods=['POST'])
def add_column():
    data = request.json
    filename = data.get('filename')
    column_name = data.get('column_name')
    default_value = data.get('default_value', '')
    
    filepath = os.path.join(app.config['UPLOAD_FOLDER'], filename)
    
    try:
        if filename.endswith('.csv'):
            df = pd.read_csv(filepath)
        else:
            df = pd.read_excel(filepath)
        
        df[column_name] = default_value
        
        output_filename = f"added_column_{filename}"
        output_path = os.path.join(app.config['UPLOAD_FOLDER'], output_filename)
        
        if filename.endswith('.csv'):
            df.to_csv(output_path, index=False)
        else:
            df.to_excel(output_path, index=False)
        
        return jsonify({
            'success': True,
            'filename': output_filename
        })
    except Exception as e:
        return jsonify({'error': str(e)}), 400

@app.route('/split_by_column', methods=['POST'])
def split_by_column():
    data = request.json
    filename = data.get('filename')
    split_column = data.get('column')
    
    filepath = os.path.join(app.config['UPLOAD_FOLDER'], filename)
    
    try:
        if filename.endswith('.csv'):
            df = pd.read_csv(filepath)
        else:
            df = pd.read_excel(filepath)
        
        # Get unique values in the column
        unique_values = df[split_column].dropna().unique()
        
        files_created = []
        for value in unique_values:
            df_filtered = df[df[split_column] == value]
            safe_value = str(value).replace('/', '_').replace('\\', '_')[:50]
            output_filename = f"split_{safe_value}_{filename}"
            output_path = os.path.join(app.config['UPLOAD_FOLDER'], output_filename)
            
            if filename.endswith('.csv'):
                df_filtered.to_csv(output_path, index=False)
            else:
                df_filtered.to_excel(output_path, index=False)
            
            files_created.append({'name': output_filename, 'value': str(value), 'rows': len(df_filtered)})
        
        return jsonify({
            'success': True,
            'files': files_created
        })
    except Exception as e:
        return jsonify({'error': str(e)}), 400

@app.route('/find_replace', methods=['POST'])
def find_replace():
    data = request.json
    filename = data.get('filename')
    column = data.get('column')
    find_text = data.get('find_text')
    replace_text = data.get('replace_text')
    
    filepath = os.path.join(app.config['UPLOAD_FOLDER'], filename)
    
    try:
        if filename.endswith('.csv'):
            df = pd.read_csv(filepath)
        else:
            df = pd.read_excel(filepath)
        
        if column == 'all':
            # Replace in all columns
            df = df.applymap(lambda x: str(x).replace(find_text, replace_text) if isinstance(x, str) else x)
        else:
            # Replace in specific column
            df[column] = df[column].astype(str).str.replace(find_text, replace_text)
        
        output_filename = f"replaced_{filename}"
        output_path = os.path.join(app.config['UPLOAD_FOLDER'], output_filename)
        
        if filename.endswith('.csv'):
            df.to_csv(output_path, index=False)
        else:
            df.to_excel(output_path, index=False)
        
        return jsonify({
            'success': True,
            'filename': output_filename
        })
    except Exception as e:
        return jsonify({'error': str(e)}), 400

@app.route('/capitalize_text', methods=['POST'])
def capitalize_text():
    data = request.json
    filename = data.get('filename')
    columns = data.get('columns', [])
    case_type = data.get('case_type', 'title')  # title, upper, lower
    
    filepath = os.path.join(app.config['UPLOAD_FOLDER'], filename)
    
    try:
        if filename.endswith('.csv'):
            df = pd.read_csv(filepath)
        else:
            df = pd.read_excel(filepath)
        
        for col in columns:
            if case_type == 'upper':
                df[col] = df[col].astype(str).str.upper()
            elif case_type == 'lower':
                df[col] = df[col].astype(str).str.lower()
            else:  # title
                df[col] = df[col].astype(str).str.title()
        
        output_filename = f"formatted_{filename}"
        output_path = os.path.join(app.config['UPLOAD_FOLDER'], output_filename)
        
        if filename.endswith('.csv'):
            df.to_csv(output_path, index=False)
        else:
            df.to_excel(output_path, index=False)
        
        return jsonify({
            'success': True,
            'filename': output_filename
        })
    except Exception as e:
        return jsonify({'error': str(e)}), 400

@app.route('/get_statistics', methods=['POST'])
def get_statistics():
    data = request.json
    filename = data.get('filename')
    
    filepath = os.path.join(app.config['UPLOAD_FOLDER'], filename)
    
    try:
        if filename.endswith('.csv'):
            df = pd.read_csv(filepath)
        else:
            df = pd.read_excel(filepath)
        
        stats = {
            'total_rows': len(df),
            'total_columns': len(df.columns),
            'columns': df.columns.tolist(),
            'missing_values': df.isnull().sum().to_dict(),
            'duplicate_rows': df.duplicated().sum(),
            'memory_usage': str(df.memory_usage(deep=True).sum() / 1024) + ' KB'
        }
        
        # Get value counts for each column (top 5)
        value_counts = {}
        for col in df.columns:
            if df[col].dtype == 'object':
                value_counts[col] = df[col].value_counts().head(5).to_dict()
        
        stats['value_distribution'] = value_counts
        
        return jsonify({
            'success': True,
            'statistics': stats
        })
    except Exception as e:
        return jsonify({'error': str(e)}), 400

@app.route('/download/<filename>')
def download_file(filename):
    filepath = os.path.join(app.config['UPLOAD_FOLDER'], filename)
    return send_file(filepath, as_attachment=True)

if __name__ == '__main__':
    app.run(debug=True)
