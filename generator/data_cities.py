"""Cities, zones and localities.

To add a locality: add its name to the right zone's "areas" list and rebuild.
To add a city: copy a city block, set focus=False (4 courses per locality) or
focus=True (8 courses per locality).

"study", "online" and each zone "blurb" are the local facts that make a city's
pages different from another city's. Keep them true and specific.
"""

MAHA_CET = dict(
    slug="mht-cet-physics", name="MHT-CET", full="Maharashtra Common Entrance Test", kind="entrance", classes=[11, 12],
    one="Physics for Maharashtra's state engineering entrance, practised at exam speed.",
    blurb=("MHT-CET is Maharashtra's entrance test for state engineering and pharmacy colleges. "
           "It has no negative marking and leans mostly on the Class 12 state-board syllabus, with a "
           "smaller share from Class 11, so speed and accuracy on textbook-level questions decide the score."),
    angle="Most questions are one-step or two-step problems. The work is in doing them fast and without slips.",
)
CUET = dict(
    slug="cuet-physics", name="CUET", full="Common University Entrance Test (UG)", kind="entrance", classes=[12],
    one="Class 12 NCERT physics for the central universities entrance test.",
    blurb=("CUET (UG) is the common entrance test for central universities, including Delhi University. "
           "The physics paper is set from the Class 12 NCERT syllabus, so it rewards a thorough reading of "
           "the textbook and quick, accurate MCQ solving."),
    angle="A student who knows NCERT Class 12 line by line and has practised timed MCQs is well placed.",
)

CITIES = [
    # ------------------------------------------------------------------ BANGALORE
    dict(
        slug="bangalore", name="Bangalore", aka="Bengaluru", state="Karnataka", focus=True,
        boards="Karnataka PUC, CBSE and ISC",
        study=("Bangalore's Class 11 and 12 students are split between PU colleges, which follow the "
               "Karnataka PUC syllabus, and CBSE or ISC schools. Engineering aspirants usually write KCET "
               "and COMEDK along with JEE Main."),
        online=("Bangalore traffic can turn a five-kilometre trip to tuition into an hour. "
                "A live online class removes that trip altogether."),
        cet=dict(
            slug="kcet-physics", name="KCET", full="Karnataka Common Entrance Test", kind="entrance", classes=[11, 12],
            one="PUC physics for the Karnataka engineering entrance, practised at exam speed.",
            blurb=("KCET is the Karnataka entrance test for state engineering seats, set on the I and II PUC "
                   "syllabus. There is no negative marking, so the paper rewards quick recall of formulas and "
                   "steady accuracy across every question. Many students write COMEDK for private colleges too."),
            angle="KCET physics is the PUC textbook at speed, with no penalty for attempting every question.",
        ),
        zones=[
            dict(name="South Bangalore",
                 blurb="the older residential south, home to many of the city's long-established PU colleges",
                 areas=["Jayanagar", "JP Nagar", "Banashankari", "Basavanagudi", "BTM Layout",
                        "Kumaraswamy Layout", "Padmanabhanagar", "Uttarahalli", "Bannerghatta Road",
                        "Arekere", "Hulimavu", "Kanakapura Road", "Girinagar", "Chamarajpet", "Wilson Garden"]),
            dict(name="South-East Bangalore",
                 blurb="the Koramangala, HSR Layout and Sarjapur Road belt, close to the Outer Ring Road tech parks",
                 areas=["Koramangala", "HSR Layout", "Bellandur", "Sarjapur Road", "Electronic City",
                        "Bommanahalli", "Begur"]),
            dict(name="East Bangalore",
                 blurb="the Indiranagar, Marathahalli and Whitefield side, built up around the eastern tech corridors",
                 areas=["Indiranagar", "Whitefield", "Marathahalli", "Brookefield", "Kadugodi", "Varthur",
                        "Hoodi", "Mahadevapura", "KR Puram", "CV Raman Nagar", "Domlur", "Old Airport Road",
                        "Kaggadasapura", "Ramamurthy Nagar"]),
            dict(name="North Bangalore",
                 blurb="the Hebbal and Yelahanka side, on the way to the airport",
                 areas=["Hebbal", "Yelahanka", "RT Nagar", "Sahakara Nagar", "Vidyaranyapura", "Sanjaynagar",
                        "Sadashivanagar", "Hennur", "Thanisandra", "Kalyan Nagar", "HRBR Layout",
                        "Banaswadi", "Kammanahalli", "Jakkur"]),
            dict(name="West Bangalore",
                 blurb="the Rajajinagar, Malleshwaram and Vijayanagar side, one of the city's traditional education belts",
                 areas=["Rajajinagar", "Malleshwaram", "Vijayanagar", "Basaveshwaranagar", "Nagarbhavi",
                        "Yeshwanthpur", "Jalahalli", "Kengeri", "Rajarajeshwari Nagar", "Mahalakshmi Layout"]),
            dict(name="Central Bangalore",
                 blurb="the old Cantonment and the city centre",
                 areas=["Shivajinagar", "Richmond Town", "Frazer Town", "Cox Town", "Ulsoor", "Shanti Nagar"]),
        ],
    ),
    # ------------------------------------------------------------------ PUNE
    dict(
        slug="pune", name="Pune", aka="", state="Maharashtra", focus=True,
        boards="Maharashtra State Board (HSC), CBSE and ISC",
        study=("Pune students typically move to a junior college after Class 10 and follow the Maharashtra "
               "State Board HSC syllabus, though the city also has many CBSE schools. MHT-CET and JEE Main "
               "are the two exams most engineering aspirants here prepare for together."),
        online=("Pune's coaching classes cluster in a few parts of the city. A live online class takes the "
                "travel out of the timetable wherever the student lives."),
        cet=MAHA_CET,
        zones=[
            dict(name="West Pune",
                 blurb="the Kothrud, Baner and Aundh side of the city",
                 areas=["Kothrud", "Karve Nagar", "Warje", "Bavdhan", "Pashan", "Baner", "Balewadi",
                        "Aundh", "Sus", "Erandwane"]),
            dict(name="Pimpri-Chinchwad and Hinjewadi",
                 blurb="the twin city and the IT belt around Wakad and Hinjewadi",
                 areas=["Wakad", "Hinjewadi", "Pimple Saudagar", "Pimple Nilakh", "Pimple Gurav", "Pimpri",
                        "Chinchwad", "Nigdi", "Akurdi", "Ravet", "Bhosari", "Moshi", "Sangvi", "Tathawade",
                        "Punawale", "Thergaon"]),
            dict(name="East Pune",
                 blurb="the Viman Nagar and Kharadi side, near the airport and the eastern IT parks",
                 areas=["Viman Nagar", "Kalyani Nagar", "Koregaon Park", "Kharadi", "Wagholi", "Yerwada",
                        "Vishrantwadi", "Dhanori", "Lohegaon", "Mundhwa", "Tingre Nagar"]),
            dict(name="South Pune",
                 blurb="the Hadapsar, Kondhwa, Katraj and Sinhagad Road side",
                 areas=["Hadapsar", "Magarpatta", "Wanowrie", "Kondhwa", "NIBM Road", "Undri", "Katraj",
                        "Dhankawadi", "Bibwewadi", "Sahakar Nagar", "Sinhagad Road", "Dhayari", "Ambegaon",
                        "Narhe", "Fatima Nagar"]),
            dict(name="Central Pune",
                 blurb="the old city and the areas around Shivajinagar, Deccan and Camp",
                 areas=["Shivajinagar", "Deccan Gymkhana", "Sadashiv Peth", "Swargate", "Camp",
                        "Model Colony", "Khadki", "Bopodi"]),
        ],
    ),
    # ------------------------------------------------------------------ MUMBAI
    dict(
        slug="mumbai", name="Mumbai", aka="", state="Maharashtra", focus=True,
        boards="Maharashtra State Board (HSC), CBSE and ISC",
        study=("In Mumbai, Classes 11 and 12 usually mean junior college (FYJC and SYJC) under the Maharashtra "
               "State Board, with CBSE and ISC schools alongside. Engineering aspirants typically write MHT-CET "
               "as well as JEE Main."),
        online=("With train and road commutes eating into the evening, a live class at home gives a Mumbai "
                "student back an hour or two of study time."),
        cet=MAHA_CET,
        zones=[
            dict(name="South Mumbai",
                 blurb="the island city, from Colaba up to Dadar, Sion and Wadala",
                 areas=["Colaba", "Cuffe Parade", "Churchgate", "Marine Lines", "Charni Road", "Girgaon",
                        "Malabar Hill", "Breach Candy", "Peddar Road", "Tardeo", "Grant Road",
                        "Mumbai Central", "Byculla", "Worli", "Lower Parel", "Parel", "Sewri", "Prabhadevi",
                        "Dadar", "Matunga", "Mahim", "Sion", "Wadala"]),
            dict(name="Western Suburbs", inp="the Western Suburbs",
                 blurb="the Western line suburbs, from Bandra up to Dahisar",
                 areas=["Bandra", "Khar", "Santacruz", "Kalina", "Vile Parle", "Juhu", "Andheri East",
                        "Andheri West", "Versova", "Lokhandwala", "Oshiwara", "Jogeshwari", "Goregaon",
                        "Malad", "Kandivali", "Borivali", "Dahisar"]),
            dict(name="Central and Eastern Suburbs", inp="the Central and Eastern Suburbs",
                 blurb="the Central and Harbour line suburbs, from Kurla to Mulund and Chembur",
                 areas=["Kurla", "Ghatkopar", "Vidyavihar", "Vikhroli", "Kanjurmarg", "Bhandup", "Mulund",
                        "Powai", "Chandivali", "Sakinaka", "Marol", "Chembur", "Govandi", "Deonar",
                        "Mankhurd"]),
            dict(name="Mira-Bhayandar and Vasai-Virar",
                 blurb="the towns just north of the city limits on the Western line",
                 areas=["Mira Road", "Bhayandar", "Vasai", "Nalasopara", "Virar"]),
        ],
    ),
    # ------------------------------------------------------------------ DELHI
    dict(
        slug="delhi", name="Delhi", aka="New Delhi", state="Delhi", focus=True,
        boards="CBSE, with ISC in some schools",
        study=("Delhi is largely a CBSE city: most students in Classes 9 to 12 follow NCERT, and many in "
               "Classes 11 and 12 prepare for JEE or NEET alongside school. Delhi University admits through "
               "CUET, where the physics paper is drawn from the Class 12 NCERT syllabus."),
        online=("A class that starts on a laptop at home saves the metro ride to a coaching centre on the "
                "other side of the city."),
        cet=CUET,
        zones=[
            dict(name="South Delhi",
                 blurb="the belt from Saket and Hauz Khas to Kalkaji, with the Kalu Sarai coaching hub in the middle",
                 areas=["Saket", "Malviya Nagar", "Hauz Khas", "Green Park", "Greater Kailash", "Kalkaji",
                        "Chittaranjan Park", "Lajpat Nagar", "Defence Colony", "South Extension",
                        "Vasant Kunj", "Vasant Vihar", "RK Puram", "Munirka", "Safdarjung Enclave",
                        "Kalu Sarai", "Mehrauli", "Chhatarpur", "Sarita Vihar", "Jasola",
                        "New Friends Colony", "East of Kailash", "Govindpuri"]),
            dict(name="West Delhi",
                 blurb="the Janakpuri, Rajouri Garden and Punjabi Bagh side",
                 areas=["Janakpuri", "Vikaspuri", "Tilak Nagar", "Rajouri Garden", "Punjabi Bagh",
                        "Paschim Vihar", "Uttam Nagar", "Kirti Nagar", "Moti Nagar", "Patel Nagar",
                        "Hari Nagar", "Naraina"]),
            dict(name="South West Delhi",
                 blurb="the Dwarka sub-city and the neighbourhoods around it",
                 areas=["Dwarka", "Najafgarh", "Palam", "Delhi Cantt"]),
            dict(name="North Delhi",
                 blurb="the stretch from the Delhi University north campus out to Rohini and Pitampura",
                 areas=["Rohini", "Pitampura", "Shalimar Bagh", "Ashok Vihar", "Model Town",
                        "Mukherjee Nagar", "GTB Nagar", "Kamla Nagar", "Civil Lines", "Burari", "Narela"]),
            dict(name="Central Delhi",
                 blurb="the Karol Bagh and Rajendra Nagar side, close to the centre of the city",
                 areas=["Karol Bagh", "Rajendra Nagar", "Connaught Place", "Daryaganj"]),
            dict(name="East Delhi",
                 blurb="the trans-Yamuna side, from Mayur Vihar to Shahdara",
                 areas=["Mayur Vihar", "Patparganj", "Preet Vihar", "Laxmi Nagar", "Vivek Vihar",
                        "Anand Vihar", "Krishna Nagar", "Shahdara", "Dilshad Garden", "Yamuna Vihar",
                        "Vasundhara Enclave", "IP Extension"]),
        ],
    ),
    # ------------------------------------------------------------------ HYDERABAD
    dict(
        slug="hyderabad", name="Hyderabad", aka="", state="Telangana", focus=False,
        boards="Telangana Intermediate, CBSE and ISC",
        study=("Hyderabad's Class 11 and 12 students mostly study Intermediate at junior colleges under the "
               "Telangana board, and the city has a long habit of starting JEE and NEET preparation early. "
               "TG EAPCET, earlier called EAMCET, is the state entrance for engineering."),
        online=("From Kukatpally to LB Nagar is a long ride. Online, every student in Hyderabad sits in "
                "the same front row."),
        cet=dict(
            slug="eapcet-physics", name="TG EAPCET", full="Telangana Engineering, Agriculture and Pharmacy Common Entrance Test",
            kind="entrance", classes=[11, 12],
            one="Intermediate physics for the Telangana engineering entrance, practised at exam speed.",
            blurb=("TG EAPCET is Telangana's entrance test for engineering, agriculture and pharmacy seats, "
                   "based on the two-year Intermediate syllabus. It is a speed paper with no negative marking: "
                   "many questions, little time."),
            angle="Formula recall and quick calculation matter more here than long derivations.",
        ),
        zones=[
            dict(name="West Hyderabad",
                 blurb="the IT corridor around Hitech City and Gachibowli, with Kukatpally and Miyapur beyond it",
                 areas=["Gachibowli", "Madhapur", "Kondapur", "Hitech City", "Kukatpally", "Miyapur",
                        "Manikonda", "Nallagandla", "Chandanagar", "Nizampet"]),
            dict(name="Central Hyderabad",
                 blurb="the Banjara Hills, Ameerpet and Himayatnagar core",
                 areas=["Banjara Hills", "Jubilee Hills", "Ameerpet", "SR Nagar", "Begumpet",
                        "Himayatnagar", "Narayanguda"]),
            dict(name="Secunderabad and North Hyderabad",
                 blurb="the twin city and the neighbourhoods north of it",
                 areas=["Secunderabad", "Tarnaka", "Malkajgiri", "Alwal", "Kompally", "Bowenpally"]),
            dict(name="East and South Hyderabad",
                 blurb="the Dilsukhnagar, LB Nagar and Uppal side, and Mehdipatnam to the south-west",
                 areas=["Dilsukhnagar", "LB Nagar", "Uppal", "Habsiguda", "Attapur", "Mehdipatnam",
                        "Tolichowki"]),
        ],
    ),
    # ------------------------------------------------------------------ CHENNAI
    dict(
        slug="chennai", name="Chennai", aka="", state="Tamil Nadu", focus=False,
        boards="Tamil Nadu State Board, CBSE and ISC",
        study=("Chennai students follow either the Tamil Nadu State Board (+1 and +2) or CBSE. State "
               "engineering seats are filled through TNEA counselling on Class 12 marks instead of an "
               "entrance test, so board physics carries real weight here."),
        online=("Whether home is on OMR or in Anna Nagar, the class starts at the same time and nobody "
                "spends the evening on the road."),
        cet=dict(
            slug="tn-board-physics", name="TN Board", full="Tamil Nadu State Board +2 physics", kind="board", classes=[12],
            one="+2 board physics, which feeds straight into the TNEA engineering cut-off.",
            blurb=("Tamil Nadu fills its state engineering seats through TNEA counselling on +2 marks, with "
                   "no separate entrance test. Physics counts for 50 of the 200 cut-off marks, so a high "
                   "board score in physics directly lifts the cut-off."),
            angle="Textbook-exact answers and the book-back problems are worth drilling until they are automatic.",
        ),
        zones=[
            dict(name="South Chennai",
                 blurb="the stretch from Adyar down the OMR and GST Road corridors",
                 areas=["Adyar", "Besant Nagar", "Thiruvanmiyur", "Velachery", "Guindy", "Tambaram",
                        "Chromepet", "Pallavaram", "Medavakkam", "Sholinganallur", "Perungudi",
                        "Nanganallur", "Madipakkam"]),
            dict(name="Central Chennai",
                 blurb="the T Nagar, Mylapore and Nungambakkam core",
                 areas=["T Nagar", "Mylapore", "Nungambakkam", "Kodambakkam", "Alwarpet", "Egmore",
                        "Kilpauk", "Ashok Nagar", "KK Nagar", "Saidapet"]),
            dict(name="West and North Chennai",
                 blurb="the Anna Nagar, Porur and Ambattur side, and Perambur to the north",
                 areas=["Anna Nagar", "Mogappair", "Porur", "Valasaravakkam", "Vadapalani", "Ambattur",
                        "Perambur", "Kolathur"]),
        ],
    ),
    # ------------------------------------------------------------------ KOLKATA
    dict(
        slug="kolkata", name="Kolkata", aka="", state="West Bengal", focus=False,
        boards="West Bengal Higher Secondary, CBSE and ISC",
        study=("Kolkata has a strong mix of West Bengal board, CBSE and ISC schools. For state engineering "
               "colleges such as Jadavpur University, students write WBJEE in addition to JEE Main."),
        online=("A live online class means a student in Behala and a student in Salt Lake get the same "
                "teacher without either crossing the city."),
        cet=dict(
            slug="wbjee-physics", name="WBJEE", full="West Bengal Joint Entrance Examination", kind="entrance", classes=[11, 12],
            one="Physics for the West Bengal engineering entrance, from quick questions to multiple-correct ones.",
            blurb=("WBJEE is West Bengal's engineering entrance test. Its physics questions range from quick "
                   "one-mark problems to multiple-correct questions, so the paper asks for both speed and depth."),
            angle="The multiple-correct questions punish half-understood concepts, so the theory has to be clean.",
        ),
        zones=[
            dict(name="South Kolkata",
                 blurb="the stretch from Ballygunge and Bhowanipore down to Jadavpur, Garia and Behala",
                 areas=["Ballygunge", "Gariahat", "Jadavpur", "Tollygunge", "Behala", "New Alipore",
                        "Alipore", "Bhowanipore", "Kalighat", "Garia", "Santoshpur", "Kasba", "Dhakuria",
                        "Lake Gardens", "Park Circus"]),
            dict(name="North Kolkata",
                 blurb="the older north of the city, out to Dum Dum and Baranagar",
                 areas=["Shyambazar", "Dum Dum", "Baranagar", "Ultadanga", "Maniktala", "Lake Town"]),
            dict(name="East Kolkata",
                 blurb="the Salt Lake, New Town and EM Bypass side",
                 areas=["Salt Lake", "New Town", "Rajarhat", "Kankurgachi", "Beliaghata"]),
            dict(name="Howrah",
                 blurb="across the Hooghly from the city",
                 areas=["Howrah", "Shibpur"]),
        ],
    ),
    # ------------------------------------------------------------------ AHMEDABAD
    dict(
        slug="ahmedabad", name="Ahmedabad", aka="", state="Gujarat", focus=False,
        boards="Gujarat Board (GSEB) and CBSE",
        study=("Ahmedabad students study under the Gujarat board or CBSE. State engineering and pharmacy "
               "admissions use GUJCET together with Class 12 board results, and JEE and NEET aspirants "
               "prepare for those alongside."),
        online=("From Bopal to Maninagar is most of the city. Online, the class comes to the student."),
        cet=dict(
            slug="gujcet-physics", name="GUJCET", full="Gujarat Common Entrance Test", kind="entrance", classes=[12],
            one="Class 12 physics for the Gujarat entrance test and the board exam together.",
            blurb=("GUJCET is Gujarat's entrance test for state engineering and pharmacy colleges, set on the "
                   "Class 12 syllabus. Merit is drawn from the GUJCET score together with board marks, so "
                   "one round of solid Class 12 preparation serves both."),
            angle="Because board marks count too, written answers and MCQ speed are practised side by side.",
        ),
        zones=[
            dict(name="West Ahmedabad",
                 blurb="the newer city west of the Sabarmati, from Navrangpura to SG Highway and Bopal",
                 areas=["Satellite", "Bodakdev", "Vastrapur", "Thaltej", "Prahlad Nagar", "SG Highway",
                        "Bopal", "South Bopal", "Navrangpura", "Paldi", "Ambawadi", "Memnagar",
                        "Naranpura", "Ghatlodia", "Gota", "Chandkheda", "Sabarmati", "Motera"]),
            dict(name="East Ahmedabad",
                 blurb="the Maninagar, Nikol and Naroda side, east of the river",
                 areas=["Maninagar", "Nikol", "Naroda", "Vastral", "Bapunagar", "Isanpur"]),
        ],
    ),
    # ------------------------------------------------------------------ GURGAON
    dict(
        slug="gurgaon", name="Gurgaon", aka="Gurugram", state="Haryana", focus=False,
        boards="CBSE, with IB and Cambridge schools",
        study=("Gurgaon's schools are largely CBSE, with several international-curriculum schools as well. "
               "Most Class 11 and 12 science students here are preparing for JEE or NEET, and many also "
               "sit CUET for Delhi University."),
        online=("Gurgaon is spread out along its sector roads. A live online class means no evening drive "
                "to a coaching centre and back."),
        cet=CUET,
        zones=[
            dict(name="East Gurgaon",
                 blurb="the DLF phases, Sushant Lok and the Golf Course Road and Sohna Road sectors",
                 areas=["DLF Phase 1", "DLF Phase 2", "DLF Phase 3", "DLF Phase 4", "DLF Phase 5",
                        "Sushant Lok", "Golf Course Road", "Golf Course Extension Road", "Sector 56",
                        "Sector 57", "South City 1", "South City 2", "Sohna Road", "Nirvana Country"]),
            dict(name="West Gurgaon",
                 blurb="the old city and the newer sectors towards the Dwarka Expressway",
                 areas=["Old Gurgaon", "Sector 14", "Palam Vihar", "Dwarka Expressway", "New Gurgaon"]),
        ],
    ),
    # ------------------------------------------------------------------ NOIDA
    dict(
        slug="noida", name="Noida", aka="Greater Noida", state="Uttar Pradesh", focus=False,
        boards="CBSE, with ISC in some schools",
        study=("Noida and Greater Noida schools are mostly CBSE. Class 11 and 12 science students here "
               "commonly prepare for JEE or NEET alongside school, and CUET is the route into Delhi "
               "University."),
        online=("From Sector 15 to Noida Extension is a long way by road. Online, the distance stops mattering."),
        cet=CUET,
        zones=[
            dict(name="Central Noida",
                 blurb="the older sectors near the Delhi border and the Sector 62 side",
                 areas=["Sector 15", "Sector 18", "Sector 27", "Sector 37", "Sector 50", "Sector 62"]),
            dict(name="South Noida",
                 blurb="the sectors along the Noida-Greater Noida Expressway and the residential 70s sectors",
                 areas=["Sector 76", "Sector 78", "Sector 93", "Sector 137", "Sector 150"]),
            dict(name="Greater Noida",
                 blurb="the newer townships beyond Noida proper",
                 areas=["Noida Extension", "Greater Noida", "Knowledge Park"]),
        ],
    ),
    # ------------------------------------------------------------------ GHAZIABAD
    dict(
        slug="ghaziabad", name="Ghaziabad", aka="", state="Uttar Pradesh", focus=False,
        boards="CBSE, with ISC in some schools",
        study=("Most Ghaziabad schools follow CBSE. Science students in Classes 11 and 12 here usually "
               "prepare for JEE or NEET, and many target Delhi University through CUET."),
        online=("Students in Indirapuram or Raj Nagar no longer need to travel into Delhi for a good "
                "physics class. It comes to their screen."),
        cet=CUET,
        zones=[
            dict(name="Trans-Hindon Ghaziabad",
                 blurb="the Indirapuram, Vaishali and Vasundhara side next to Delhi and Noida",
                 areas=["Indirapuram", "Vaishali", "Vasundhara", "Kaushambi", "Crossings Republik",
                        "Sahibabad"]),
            dict(name="Ghaziabad city",
                 blurb="the main city east of the Hindon river",
                 areas=["Raj Nagar", "Raj Nagar Extension", "Kavi Nagar", "Shastri Nagar", "Mohan Nagar"]),
        ],
    ),
    # ------------------------------------------------------------------ FARIDABAD
    dict(
        slug="faridabad", name="Faridabad", aka="", state="Haryana", focus=False,
        boards="CBSE and Haryana Board",
        study=("Faridabad schools are mostly CBSE, with some under the Haryana board. Science students "
               "here typically prepare for JEE or NEET, and CUET is the route into Delhi University."),
        online=("A live online class saves Faridabad students the trip up Mathura Road to a Delhi "
                "coaching centre."),
        cet=CUET,
        zones=[
            dict(name="Central Faridabad",
                 blurb="the planned sectors along the Delhi-Mathura road",
                 areas=["Sector 15", "Sector 16", "Sector 21", "Sector 28", "Sector 37"]),
            dict(name="West and Greater Faridabad",
                 blurb="the NIT area, Ballabgarh and the newer Neharpar sectors",
                 areas=["NIT Faridabad", "Greater Faridabad", "Ballabgarh", "Surajkund", "Sainik Colony"]),
        ],
    ),
    # ------------------------------------------------------------------ NAVI MUMBAI
    dict(
        slug="navi-mumbai", name="Navi Mumbai", aka="", state="Maharashtra", focus=False,
        boards="Maharashtra State Board (HSC) and CBSE",
        study=("Navi Mumbai students attend CBSE schools or move to junior college under the Maharashtra "
               "State Board after Class 10. Engineering aspirants here usually prepare for MHT-CET and "
               "JEE Main together."),
        online=("A live online class means no Harbour line trip into Mumbai for coaching."),
        cet=MAHA_CET,
        zones=[
            dict(name="North Navi Mumbai",
                 blurb="the nodes from Vashi up to Airoli along the Thane-Belapur road",
                 areas=["Vashi", "Sanpada", "Kopar Khairane", "Ghansoli", "Airoli"]),
            dict(name="South Navi Mumbai",
                 blurb="the nodes from Nerul and Belapur down to Kharghar and Panvel",
                 areas=["Nerul", "Seawoods", "CBD Belapur", "Kharghar", "Kamothe", "Panvel",
                        "New Panvel", "Ulwe"]),
        ],
    ),
    # ------------------------------------------------------------------ THANE
    dict(
        slug="thane", name="Thane", aka="", state="Maharashtra", focus=False,
        boards="Maharashtra State Board (HSC) and CBSE",
        study=("Thane students follow the Maharashtra State Board through junior college or study in CBSE "
               "schools. MHT-CET and JEE Main are the usual pair of exams for engineering aspirants."),
        online=("From Ghodbunder Road or Dombivli, getting to a coaching class can take longer than the "
                "class itself. Online, it takes no time at all."),
        cet=MAHA_CET,
        zones=[
            dict(name="Thane city",
                 blurb="the Thane West neighbourhoods from the station area out along Ghodbunder Road",
                 areas=["Ghodbunder Road", "Hiranandani Estate", "Majiwada", "Naupada", "Kolshet",
                        "Manpada", "Vasant Vihar", "Wagle Estate", "Kalwa"]),
            dict(name="Kalyan-Dombivli belt", inp="the Kalyan-Dombivli belt",
                 blurb="the Central line towns beyond Thane",
                 areas=["Kalyan", "Dombivli", "Ambernath", "Badlapur", "Ulhasnagar"]),
        ],
    ),
]

FOCUS_ORDER = ["bangalore", "pune", "mumbai", "delhi"]

# State exams by slug, so a city added from the admin panel can pick one.
EXAMS = {}
for _c in CITIES:
    EXAMS.setdefault(_c["cet"]["slug"], _c["cet"])

from overrides import apply_cities   # noqa: E402
apply_cities(CITIES, FOCUS_ORDER, EXAMS)
