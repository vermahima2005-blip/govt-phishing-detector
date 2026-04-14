from flask import Flask, request, jsonify
from flask_cors import CORS
import json

app = Flask(__name__)
CORS(app)

# 65+ VERIFIED GOVERNMENT WEBSITES WITH AADHAAR
verified_sites = {
    "government_schemes": [
        {"name": "PM Kisan Samman Nidhi", "url": "https://pmkisan.gov.in", "category": "Scheme", "description": "Farmer income support scheme"},
        {"name": "PM Awas Yojana", "url": "https://pmaymis.gov.in", "category": "Scheme", "description": "Housing for all scheme"},
        {"name": "Ayushman Bharat", "url": "https://pmjay.gov.in", "category": "Scheme", "description": "Health insurance scheme"},
        {"name": "Digital India", "url": "https://digitalindia.gov.in", "category": "Scheme", "description": "Digital empowerment mission"},
        {"name": "Skill India", "url": "https://skillindia.gov.in", "category": "Scheme", "description": "Skill development program"},
        {"name": "Startup India", "url": "https://startupindia.gov.in", "category": "Scheme", "description": "Startup ecosystem support"},
        {"name": "National Health Mission", "url": "https://nhm.gov.in", "category": "Scheme", "description": "Healthcare mission"},
        {"name": "Swachh Bharat Mission", "url": "https://swachhbharatmission.gov.in", "category": "Scheme", "description": "Clean India mission"},
        {"name": "Make in India", "url": "https://makeinindia.gov.in", "category": "Scheme", "description": "Manufacturing initiative"},
        {"name": "Beti Bachao Beti Padhao", "url": "https://wcd.nic.in/bbbp-schemes", "category": "Scheme", "description": "Save girl child scheme"},
        {"name": "Jal Jeevan Mission", "url": "https://jaljeevanmission.gov.in", "category": "Scheme", "description": "Water supply scheme"},
        {"name": "Standup India", "url": "https://standupmitra.in", "category": "Scheme", "description": "Women entrepreneurship"},
        {"name": "Sagarmala Project", "url": "https://sagarmala.gov.in", "category": "Scheme", "description": "Port development scheme"},
        {"name": "BharatNet", "url": "https://bharatnet.gov.in", "category": "Scheme", "description": "Broadband connectivity"},
        {"name": "Solar Mission", "url": "https://mnre.gov.in", "category": "Scheme", "description": "Solar energy initiative"},
        {"name": "FAME India", "url": "https://fame-india.gov.in", "category": "Scheme", "description": "Electric vehicle promotion"},
        {"name": "National Pension Scheme", "url": "https://npscra.nsdl.co.in", "category": "Scheme", "description": "Pension scheme"},
        {"name": "Sukanya Samriddhi", "url": "https://www.indiapost.gov.in", "category": "Scheme", "description": "Girl child savings scheme"},
        {"name": "Kisan Credit Card", "url": "https://www.kcc.gov.in", "category": "Scheme", "description": "Farmer credit scheme"},
        {"name": "Soil Health Card", "url": "https://soilhealth.dac.gov.in", "category": "Scheme", "description": "Soil testing scheme"}
    ],
    "government_services": [
        {"name": "UIDAI Aadhaar", "url": "https://uidai.gov.in", "category": "Service", "description": "Official UIDAI Aadhaar website | aadhar card download update"},
        {"name": "Aadhaar Authentication", "url": "https://auth.uidai.gov.in", "category": "Service", "description": "Aadhaar authentication services | verify aadhaar"},
        {"name": "mAadhaar App", "url": "https://uidai.gov.in/maadhaar.html", "category": "Service", "description": "Official mAadhaar mobile app | aadhaar on phone"},
        {"name": "Aadhaar Bank Seeding", "url": "https://uidai.gov.in/bank-seeding.html", "category": "Service", "description": "Link Aadhaar with bank account"},
        {"name": "Income Tax e-Filing", "url": "https://incometaxindiaefiling.gov.in", "category": "Service", "description": "Income tax return filing | ITR refund pan card"},
        {"name": "EPFO", "url": "https://epfindia.gov.in", "category": "Service", "description": "Provident fund services | pf epf claim passbook"},
        {"name": "Passport Seva", "url": "https://passportindia.gov.in", "category": "Service", "description": "Passport application | passport renewal appointment"},
        {"name": "DigiLocker", "url": "https://digilocker.gov.in", "category": "Service", "description": "Digital document storage | digilocker certificate"},
        {"name": "NSDL PAN", "url": "https://www.tin-nsdl.com", "category": "Service", "description": "PAN card services | pan card apply new"},
        {"name": "MyGov", "url": "https://mygov.in", "category": "Service", "description": "Citizen engagement platform | mygov discuss"},
        {"name": "UMANG App", "url": "https://umang.gov.in", "category": "Service", "description": "Unified government app | umang download"},
        {"name": "eHospital", "url": "https://ehospital.gov.in", "category": "Service", "description": "Online hospital services | hospital appointment"},
        {"name": "National Scholarship", "url": "https://scholarships.gov.in", "category": "Service", "description": "Scholarship portal | scholarship student"},
        {"name": "Voter Services", "url": "https://voterportal.eci.gov.in", "category": "Service", "description": "Voter registration | voter id card election"},
        {"name": "Driving License", "url": "https://parivahan.gov.in", "category": "Service", "description": "Driving license services | parivahan DL RC"},
        {"name": "CBSE", "url": "https://cbse.gov.in", "category": "Service", "description": "CBSE education board | cbse result class 10 12"},
        {"name": "IGNOU", "url": "https://ignou.ac.in", "category": "Service", "description": "Distance education | ignou admission assignment"},
        {"name": "NTA", "url": "https://nta.ac.in", "category": "Service", "description": "National Testing Agency | NTA exam neet jee"},
        {"name": "PG Portal", "url": "https://pgportal.gov.in", "category": "Service", "description": "Public grievances portal | complaint status"},
        {"name": "RTI Online", "url": "https://rtionline.gov.in", "category": "Service", "description": "RTI application portal | right to information"},
        {"name": "E-District", "url": "https://edistrict.gov.in", "category": "Service", "description": "District services online | certificate income caste"},
        {"name": "CSC Digital Seva", "url": "https://csc.gov.in", "category": "Service", "description": "Common service centers | CSC center digital"},
        {"name": "National Portal of India", "url": "https://www.india.gov.in", "category": "Service", "description": "Official government portal | india gov"}
    ],
    "job_portals": [
        {"name": "National Career Service", "url": "https://www.ncs.gov.in", "category": "Job", "description": "Government job portal"},
        {"name": "Sarkari Naukri", "url": "https://www.sarkarinaukri.gov.in", "category": "Job", "description": "Central government jobs"},
        {"name": "UPSC", "url": "https://upsc.gov.in", "category": "Job", "description": "Civil services exam"},
        {"name": "SSC", "url": "https://ssc.nic.in", "category": "Job", "description": "Staff Selection Commission"},
        {"name": "RRB", "url": "https://rrbcdg.gov.in", "category": "Job", "description": "Railway recruitment"},
        {"name": "IBPS", "url": "https://www.ibps.in", "category": "Job", "description": "Banking jobs"},
        {"name": "DRDO", "url": "https://drdo.gov.in", "category": "Job", "description": "Defense research jobs"},
        {"name": "ISRO", "url": "https://isro.gov.in", "category": "Job", "description": "Space research jobs"},
        {"name": "BIS", "url": "https://bis.gov.in", "category": "Job", "description": "Bureau of Indian Standards"},
        {"name": "PSC", "url": "https://psc.gov.in", "category": "Job", "description": "Public Service Commission"},
        {"name": "BARC", "url": "https://barc.gov.in", "category": "Job", "description": "Atomic research jobs"},
        {"name": "CSIR", "url": "https://csir.res.in", "category": "Job", "description": "Scientific research jobs"},
        {"name": "AIIMS", "url": "https://aiims.edu", "category": "Job", "description": "Medical institute jobs"},
        {"name": "IIM", "url": "https://iim.ac.in", "category": "Job", "description": "Management institute jobs"},
        {"name": "IIT", "url": "https://iit.ac.in", "category": "Job", "description": "Technology institute jobs"},
        {"name": "NIT", "url": "https://nit.ac.in", "category": "Job", "description": "National institutes of technology"},
        {"name": "BPCL", "url": "https://bharatpetroleum.in", "category": "Job", "description": "Oil sector jobs"},
        {"name": "HPCL", "url": "https://hpclcareers.in", "category": "Job", "description": "Oil sector jobs"},
        {"name": "ONGC", "url": "https://ongcindia.com", "category": "Job", "description": "Oil exploration jobs"},
        {"name": "GAIL", "url": "https://gailonline.com", "category": "Job", "description": "Gas authority jobs"},
        {"name": "NTPC", "url": "https://ntpc.co.in", "category": "Job", "description": "Power sector jobs"},
        {"name": "Power Grid", "url": "https://powergridindia.com", "category": "Job", "description": "Power transmission jobs"},
        {"name": "BHEL", "url": "https://bhel.com", "category": "Job", "description": "Heavy engineering jobs"},
        {"name": "SAIL", "url": "https://sail.co.in", "category": "Job", "description": "Steel sector jobs"},
        {"name": "Coal India", "url": "https://coalindia.in", "category": "Job", "description": "Coal mining jobs"}
    ]
}

PHISHING_KEYWORDS = ['free-money', 'govt-scheme', 'apply-now', 'urgent', 'lottery', 'prize', 'win', 'click-here', 'update-pan', 'update-aadhaar', 'verify-now']

@app.route('/api/categories', methods=['GET'])
def get_categories():
    return jsonify(verified_sites)

@app.route('/api/search', methods=['GET'])
def search():
    query = request.args.get('q', '').lower()
    results = []
    for cat, sites in verified_sites.items():
        for site in sites:
            if query in site['name'].lower() or query in site['description'].lower():
                results.append(site)
    return jsonify({'results': results})

@app.route('/api/check-website', methods=['POST'])
def check_website():
    try:
        data = request.get_json()
        url = data.get('url', '')
        
        if not url:
            return jsonify({'error': 'No URL provided'}), 400
        
        if not url.startswith(('http://', 'https://')):
            url = 'https://' + url
        
        domain = url.split('//')[-1].split('/')[0]
        
        for cat, sites in verified_sites.items():
            for site in sites:
                if site['url'] in url or site['url'].replace('https://', '') in url:
                    return jsonify({
                        'is_legitimate': True,
                        'confidence': 100,
                        'message': '✅ Verified Government Website',
                        'details': site
                    })
        
        has_gov = '.gov.in' in domain or '.nic.in' in domain
        found_phishing = [kw for kw in PHISHING_KEYWORDS if kw in url.lower()]
        
        if has_gov:
            return jsonify({
                'is_legitimate': False,
                'confidence': 50,
                'message': '⚠️ Government domain but NOT verified',
                'domain': domain
            })
        elif found_phishing:
            return jsonify({
                'is_legitimate': False,
                'confidence': 10,
                'message': '❌ PHISHING WEBSITE DETECTED!',
                'phishing_words': found_phishing
            })
        else:
            return jsonify({
                'is_legitimate': False,
                'confidence': 30,
                'message': '⚠️ Unverified Website - Be careful',
                'domain': domain
            })
        
    except Exception as e:
        return jsonify({'error': str(e)}), 500

@app.route('/api/report-phishing', methods=['POST'])
def report_phishing():
    return jsonify({'success': True, 'message': 'Thank you for reporting'})

if __name__ == '__main__':
    app.run(debug=True, port=5000)