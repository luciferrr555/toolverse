import os
from flask import Flask, render_template, make_response
from datetime import datetime

app = Flask(__name__)
app.config['SECRET_KEY'] = os.environ.get('SECRET_KEY', 'toolverse-dev-key-2026')

# ─── Tool Registry (SEO metadata for each tool) ───────────────────────────────
TOOLS = [
    {
        'slug': 'age-calculator',
        'name': 'Age Calculator',
        'title': 'Age Calculator — Calculate Your Exact Age Online Free',
        'description': 'Free online age calculator. Calculate your exact age in years, months, days, hours, and minutes from your date of birth. Instant and accurate.',
        'keywords': 'age calculator, calculate age, age calculator online, how old am I, date of birth calculator, age in days',
        'icon': '🎂',
        'category': 'Calculator',
        'color': '#f43f5e',
    },
    {
        'slug': 'qr-code-generator',
        'name': 'QR Code Generator',
        'title': 'Free QR Code Generator — Create QR Codes Instantly',
        'description': 'Generate free QR codes for any URL, text, WiFi, or contact info. Download as PNG. No signup required. Fast and easy QR code maker.',
        'keywords': 'qr code generator, free qr code, create qr code, qr code maker, generate qr code online',
        'icon': '📱',
        'category': 'Generator',
        'color': '#8b5cf6',
    },
    {
        'slug': 'bmi-calculator',
        'name': 'BMI Calculator',
        'title': 'BMI Calculator — Check Your Body Mass Index Free',
        'description': 'Free BMI calculator. Enter your height and weight to instantly check your Body Mass Index. Know if you are underweight, normal, overweight, or obese.',
        'keywords': 'bmi calculator, body mass index, bmi check, calculate bmi, bmi online, weight calculator',
        'icon': '⚖️',
        'category': 'Health',
        'color': '#10b981',
    },
    {
        'slug': 'password-generator',
        'name': 'Password Generator',
        'title': 'Strong Password Generator — Create Secure Passwords Free',
        'description': 'Generate strong, random, and secure passwords instantly. Customize length, include uppercase, numbers, symbols. Free online password generator.',
        'keywords': 'password generator, strong password, random password generator, secure password, password maker',
        'icon': '🔐',
        'category': 'Security',
        'color': '#f59e0b',
    },
    {
        'slug': 'word-counter',
        'name': 'Word Counter',
        'title': 'Word Counter — Count Words, Characters, Sentences Free',
        'description': 'Free online word counter tool. Count words, characters, sentences, paragraphs, and reading time. Perfect for essays, articles, and social media.',
        'keywords': 'word counter, character counter, word count, count words online, text counter, letter counter',
        'icon': '📝',
        'category': 'Text',
        'color': '#3b82f6',
    },
    {
        'slug': 'json-formatter',
        'name': 'JSON Formatter',
        'title': 'JSON Formatter & Validator — Beautify JSON Online Free',
        'description': 'Free online JSON formatter, validator, and beautifier. Format, minify, and validate JSON data instantly. Best JSON viewer for developers.',
        'keywords': 'json formatter, json beautifier, json validator, format json online, json viewer, json pretty print',
        'icon': '{ }',
        'category': 'Developer',
        'color': '#6366f1',
    },
    {
        'slug': 'color-picker',
        'name': 'Color Picker',
        'title': 'Color Picker — Pick Colors, Get HEX, RGB, HSL Codes Free',
        'description': 'Free online color picker tool. Pick any color and get HEX, RGB, and HSL codes instantly. Generate color palettes for your designs.',
        'keywords': 'color picker, hex color picker, rgb color picker, color code, color palette generator, pick color online',
        'icon': '🎨',
        'category': 'Design',
        'color': '#ec4899',
    },
    {
        'slug': 'percentage-calculator',
        'name': 'Percentage Calculator',
        'title': 'Percentage Calculator — Calculate Percentages Online Free',
        'description': 'Free percentage calculator. Calculate what percent of a number, percentage increase/decrease, and percentage difference. Fast and easy.',
        'keywords': 'percentage calculator, calculate percentage, percent calculator, percentage increase, percentage decrease',
        'icon': '%',
        'category': 'Calculator',
        'color': '#14b8a6',
    },
    {
        'slug': 'lorem-ipsum-generator',
        'name': 'Lorem Ipsum Generator',
        'title': 'Lorem Ipsum Generator — Generate Dummy Text Free',
        'description': 'Free lorem ipsum generator. Generate placeholder text in paragraphs, sentences, or words for your design mockups and web projects.',
        'keywords': 'lorem ipsum generator, dummy text generator, placeholder text, lorem ipsum, filler text',
        'icon': '📄',
        'category': 'Text',
        'color': '#a855f7',
    },
    {
        'slug': 'base64-encoder',
        'name': 'Base64 Encoder/Decoder',
        'title': 'Base64 Encode & Decode — Online Converter Free',
        'description': 'Free online Base64 encoder and decoder. Convert text to Base64 or decode Base64 to text instantly. Supports UTF-8.',
        'keywords': 'base64 encode, base64 decode, base64 converter, base64 online, encode base64, decode base64',
        'icon': '🔣',
        'category': 'Developer',
        'color': '#0ea5e9',
    },
    {
        'slug': 'uuid-generator',
        'name': 'UUID Generator',
        'title': 'UUID Generator — Generate Random UUIDs Online Free',
        'description': 'Free online UUID/GUID generator. Generate version 4 random UUIDs instantly. Bulk generate multiple UUIDs. Copy with one click.',
        'keywords': 'uuid generator, guid generator, random uuid, generate uuid online, uuid v4, unique id generator',
        'icon': '🆔',
        'category': 'Developer',
        'color': '#64748b',
    },
    {
        'slug': 'case-converter',
        'name': 'Text Case Converter',
        'title': 'Text Case Converter — UPPERCASE, lowercase, Title Case Free',
        'description': 'Free online text case converter. Convert text to UPPERCASE, lowercase, Title Case, Sentence case, camelCase, and more instantly.',
        'keywords': 'case converter, uppercase converter, lowercase converter, title case, text converter, change text case',
        'icon': 'Aa',
        'category': 'Text',
        'color': '#22c55e',
    },
]

CATEGORIES = {}
for t in TOOLS:
    cat = t['category']
    if cat not in CATEGORIES:
        CATEGORIES[cat] = []
    CATEGORIES[cat].append(t)


# ─── Routes ────────────────────────────────────────────────────────────────────

@app.route('/')
def index():
    return render_template('index.html', tools=TOOLS, categories=CATEGORIES)


@app.route('/<slug>')
def tool_page(slug):
    tool = next((t for t in TOOLS if t['slug'] == slug), None)
    if not tool:
        return render_template('index.html', tools=TOOLS, categories=CATEGORIES), 404
    return render_template(f'tools/{slug}.html', tool=tool, tools=TOOLS)


@app.route('/sitemap.xml')
def sitemap():
    now = datetime.now().strftime('%Y-%m-%d')
    xml = '<?xml version="1.0" encoding="UTF-8"?>\n'
    xml += '<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n'
    xml += f'  <url><loc>https://toolverse.onrender.com/</loc><lastmod>{now}</lastmod><priority>1.0</priority></url>\n'
    for t in TOOLS:
        xml += f'  <url><loc>https://toolverse.onrender.com/{t["slug"]}</loc><lastmod>{now}</lastmod><priority>0.9</priority></url>\n'
    xml += '</urlset>'
    resp = make_response(xml)
    resp.headers['Content-Type'] = 'application/xml'
    return resp


@app.route('/robots.txt')
def robots():
    txt = "User-agent: *\nAllow: /\nSitemap: https://toolverse.onrender.com/sitemap.xml\n"
    resp = make_response(txt)
    resp.headers['Content-Type'] = 'text/plain'
    return resp


if __name__ == '__main__':
    app.run(debug=True, host='0.0.0.0', port=5001)
