from flask import Flask, render_template, request
import pandas as pd

app = Flask(__name__, template_folder='.')

# Database with Spam and Safe keywords
data = {
    'keyword': [
        'winner', 'free', 'cash', 'urgent', 'click here', 'prize', 'offer', 'account', 'verify', 'lottery',
        'meeting', 'hello', 'attached', 'schedule', 'invoice', 'project', 'thanks', 'team', 'regards', 'update'
    ],
    'type': [
        'Spam', 'Spam', 'Spam', 'Spam', 'Spam', 'Spam', 'Spam', 'Spam', 'Spam', 'Spam',
        'Safe', 'Safe', 'Safe', 'Safe', 'Safe', 'Safe', 'Safe', 'Safe', 'Safe', 'Safe'
    ]
}
df = pd.DataFrame(data)

@app.route('/', methods=['GET', 'POST'])
def home():
    prediction = None
    message_status = None   # 👈 new
    spam_pct = 0
    safe_pct = 0

    if request.method == 'POST':
        message = request.form.get('message', '').lower()

        spam_hits = sum(
            1 for word in df[df['type'] == 'Spam']['keyword']
            if word in message
        )

        safe_hits = sum(
            1 for word in df[df['type'] == 'Safe']['keyword']
            if word in message
        )

        total_hits = spam_hits + safe_hits

        # 🔴 NO KEYWORD FOUND
        if total_hits == 0:
            message_status = "Text not found in dataset"
            prediction = None
            spam_pct = 0
            safe_pct = 0

        # 🟢 KEYWORDS FOUND
        else:
            spam_pct = round((spam_hits / total_hits) * 100)
            safe_pct = 100 - spam_pct
            prediction = "Spam" if spam_pct > 50 else "Safe"

    return render_template(
        'design.html',
        prediction=prediction,
        spam_pct=spam_pct,
        safe_pct=safe_pct,
        message_status=message_status   # 👈 send to UI
    )

if __name__ == '__main__':
    app.run(debug=True)
