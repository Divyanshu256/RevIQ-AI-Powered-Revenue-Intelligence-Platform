from flask import Flask, request, jsonify, render_template_string
from ai_analyst import answer_question, read_kpis

app = Flask(__name__)
data = read_kpis()

HTML = """
<!DOCTYPE html>
<html><head><title>RevIQ</title>
<style>
  body{font-family:Arial,sans-serif;max-width:720px;margin:40px auto;padding:20px}
  h1{color:#1A3557}
  input{width:72%;padding:10px;border:1px solid #ccc;border-radius:6px;font-size:14px}
  button{padding:10px 20px;background:#1A3557;color:#fff;border:none;border-radius:6px;cursor:pointer}
  #ans{margin-top:20px;padding:16px;background:#eef4ff;border-radius:8px;
       white-space:pre-wrap;font-size:14px;min-height:60px}
</style></head>
<body>
<h1>RevIQ — AI Revenue Analyst</h1>
<input id="q" placeholder="e.g. Which region is most profitable?" />
<button onclick="ask()">Ask</button>
<div id="ans">Your answer will appear here.</div>
<script>
async function ask(){
  const q=document.getElementById('q').value;
  document.getElementById('ans').innerText='Thinking...';
  const r=await fetch('/ask',{method:'POST',
    headers:{'Content-Type':'application/json'},
    body:JSON.stringify({question:q})});
  const d=await r.json();
  document.getElementById('ans').innerText=d.answer;
}
</script></body></html>
"""

@app.route('/')
def home(): return render_template_string(HTML)

@app.route('/ask', methods=['POST'])
def ask():
    q = request.json.get('question','')
    return jsonify({'answer': answer_question(data, q)})

if __name__ == '__main__':
    app.run(debug=True, port=5000)