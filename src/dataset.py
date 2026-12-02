CHUNKS = [
    {
        "id": "DOC-01",
        "department": "ICU",
        "text": "Mindray BeneHeart D3 defibrillator paddle gel check and 200J biphasic shock calibration protocol before every shift.",
    },
    {
        "id": "DOC-02",
        "department": "ICU",
        "text": "Philips IntelliVue MX450 patient monitor SpO2 sensor alarm threshold: set low oxygen saturation alert at 92 percent for adult ICU beds.",
    },
    {
        "id": "DOC-03",
        "department": "Radiology",
        "text": "Siemens SOMATOM go.Now CT scanner error code E-714 indicates gantry cooling fluid pressure drop; pause scans and flush coolant loop.",
    },
    {
        "id": "DOC-04",
        "department": "Lab",
        "text": "Sysmex XN-550 hematology analyzer reagent lyse replacement steps and daily QC blood sample calibration.",
    },
    {
        "id": "DOC-05",
        "department": "Emergency",
        "text": "Adult anaphylaxis emergency dosing: administer Epinephrine 0.3 mg intramuscular into the mid-outer thigh and repeat every 5 to 15 minutes if needed.",
    },
    {
        "id": "DOC-06",
        "department": "Ward",
        "text": "B. Braun Infusomat Space infusion pump occlusion alarm troubleshooting: check IV line kinks, roller clamp, and air-in-line sensor.",
    },
    {
        "id": "DOC-07",
        "department": "NICU",
        "text": "Drager Babylog VN500 neonatal ventilator humidification chamber temperature must stay between 36.5 and 37.0 degrees Celsius.",
    },
    {
        "id": "DOC-08",
        "department": "OPD",
        "text": "Post-discharge diabetes follow-up instructions: check fasting blood glucose every morning, log readings, and review HbA1c after 90 days.",
    },
    {
        "id": "DOC-09",
        "department": "Pharmacy",
        "text": "Insulin glargine cold-chain storage SOP: keep unopened vials refrigerated at 2 to 8 degrees Celsius; never freeze.",
    },
    {
        "id": "DOC-10",
        "department": "Biomedical",
        "text": "Nihon Kohden ECG-2350 thermal paper jam clearance and 12-lead cable impedance check procedure.",
    },
    {
        "id": "DOC-11",
        "department": "ICU",
        "text": "Philips IntelliVue MX750 central telemetry pairing guide and bedside module battery replacement.",
    },
    {
        "id": "DOC-12",
        "department": "Radiology",
        "text": "Siemens SOMATOM go.Top radiation dose shielding checklist for pediatric chest CT examinations.",
    },
    {
        "id": "DOC-13",
        "department": "Emergency",
        "text": "Acute ischemic stroke triage protocol: complete non-contrast head CT within 20 minutes of arrival to evaluate tPA eligibility.",
    },
    {
        "id": "DOC-14",
        "department": "Ward",
        "text": "Oxygen cylinder manifold pressure check: switch to reserve bank when primary header gauge drops below 500 PSI.",
    },
    {
        "id": "DOC-15",
        "department": "Biomedical",
        "text": "Annual preventive maintenance schedule for Mindray BeneHeart D6 defibrillator battery conditioning.",
    },
    {
        "id": "DOC-16",
        "department": "Lab",
        "text": "Centrifuge rotor imbalance error ERR-22: power off unit, verify tube weight symmetry, and inspect rubber buckets.",
    },
    {
        "id": "DOC-17",
        "department": "OPD",
        "text": "Hypertension home monitoring guide: rest seated for 5 minutes before cuff inflation and avoid caffeine 30 minutes prior.",
    },
    {
        "id": "DOC-18",
        "department": "Pharmacy",
        "text": "Amoxicillin-clavulanate pediatric suspension reconstitution: add purified water up to mark, shake well, and discard after 7 days.",
    },
    {
        "id": "DOC-19",
        "department": "NICU",
        "text": "Phototherapy unit irradiance check using radiometer at 45 cm distance from infant mattress.",
    },
    {
        "id": "DOC-20",
        "department": "Biomedical",
        "text": "Autoclave Class-B Bowie-Dick steam penetration test cycle at 134 degrees Celsius for 3.5 minutes every morning.",
    },
    {
        "id": "DOC-21",
        "department": "Emergency",
        "text": "Sepsis 1-hour bundle: measure serum lactate, obtain blood cultures before antibiotics, and start broad-spectrum IV antimicrobials.",
    },
    {
        "id": "DOC-22",
        "department": "Ward",
        "text": "Fall-risk patient wristband protocol and bedside rail safety check during night nursing rounds.",
    },
]

# 10 mixed Tamil, Tanglish, and English queries with exact model numbers & clinical concepts
EVAL_QUERIES = [
    {
        "id": "Q01",
        "lang": "Tamil + Model",
        "query": "Siemens SOMATOM go.Now E-714 error code வந்தால் என்ன செய்ய வேண்டும்?",
        "expected_id": "DOC-03",
    },
    {
        "id": "Q02",
        "lang": "Tamil",
        "query": "இன்சுலின் மருந்தை எத்தனை டிகிரி வெப்பநிலையில் குளிர்சாதன பெட்டியில் வைக்க வேண்டும்?",
        "expected_id": "DOC-09",
    },
    {
        "id": "Q03",
        "lang": "Tamil + Model",
        "query": "Philips IntelliVue MX450 மானிட்டரில் SpO2 அலாரம் அளவு எவ்வளவு?",
        "expected_id": "DOC-02",
    },
    {
        "id": "Q04",
        "lang": "Tamil",
        "query": "பக்கவாதம் (stroke) அறிகுறியுடன் வரும் நோயாளிக்கு எத்தனை நிமிடத்தில் CT scan எடுக்க வேண்டும்?",
        "expected_id": "DOC-13",
    },
    {
        "id": "Q05",
        "lang": "Tanglish + Model",
        "query": "B. Braun Infusomat Space pump occlusion alarm vantha epdi sari panradhu?",
        "expected_id": "DOC-06",
    },
    {
        "id": "Q06",
        "lang": "Tamil + Model",
        "query": "Nihon Kohden ECG-2350 பேப்பர் ஜாம் சரி செய்யும் முறை என்ன?",
        "expected_id": "DOC-10",
    },
    {
        "id": "Q07",
        "lang": "Tamil",
        "query": "குழந்தைகளுக்கான Amoxicillin மருந்து கலக்கிய பிறகு எத்தனை நாட்களில் பயன்படுத்த வேண்டும்?",
        "expected_id": "DOC-18",
    },
    {
        "id": "Q08",
        "lang": "English + Code",
        "query": "How do I fix centrifuge rotor imbalance ERR-22 in the lab?",
        "expected_id": "DOC-16",
    },
    {
        "id": "Q09",
        "lang": "Tamil + Model",
        "query": "Drager Babylog VN500 வென்டிலேட்டர் ஈரப்பத வெப்பநிலை அளவு என்ன?",
        "expected_id": "DOC-07",
    },
    {
        "id": "Q10",
        "lang": "English + Clinical",
        "query": "Emergency intramuscular epinephrine dose for adult anaphylaxis",
        "expected_id": "DOC-05",
    },
]