import argparse
import os
import random
import string
import sys
from datetime import date, timedelta

DEFAULT_SAVE_PATH = "./new"
INPUT_ROCKYOU = "./rockyou/rockyou.txt"
CLEAN_ROCKYOU = "./rockyou/rockyou_clean.txt"

MIN_LENGTH = 10
MAX_LENGTH = 15
REQUIRE_DIGIT = True
REQUIRE_ALPHA = True

MY_POOLS = [
    ["Aabdeen", "Aabid", "Aadam", "Aadil", "Aaish", "Aakif", "Aamir", "Aaqil", "Aarif", "Aasim", "Aatif", "Aayid", "Abbaad", "Abbaas", "Abdul Azeez", "Abdul Baari", "Abdul Baasid", "Abdul Fattaah", "Abdul Ghafoor", "Abdul Ghani", "Abdul Haadi", "Abdul Hai", "Abdul Hakeem", "Abdul Haleem", "Abdul Hameed", "Abdul Jabbaar", "Abdul Jaleel", "Abdul Kader", "Abdul Kareem", "Abdul Khaliq", "Abdul Lateef", "Abdul Maalik", "Abdul Majeed", "Abdul Noor", "Abdul Qayyoom", "Abdul Quddoos", "Abdul Rauf", "Abdul Waahid", "Abdul Wadood", "Abdul Wahaab", "Abdullah", "Abdur Raheem", "Abdur Rahmaan", "Abdur Raqeeb", "Abdur Rasheed", "Abdur Razzaaq", "Abdus Salam", "Abdus Samad", "Abdut Tawwab", "Abood", "Abyad", "Adeeb", "Adham", "Adnaan", "Afeef", "Ahmed", "Aiman", "Akram", "Alawi", "Ali", "Amaan", "Amaanullah", "Ameen", "Ameer", "Amjad", "Ammaar", "Amru", "Anas", "Annnees", "Anwar", "Aqeel", "Arafaat", "Arhab", "Arkaan", "Arshad", "Asad", "Aseel", "Asghar", "Ashqar", "Ashraf", "Aslam", "Asmar", "Awad", "Awf", "Awn", "Awni", "Ayyoob", "Azhaar", "Azmi", "Azzaam", "Baahir", "Baaqir", "Baasim", "Badr", "Badraan", "Badri", "Badruddeen", "Baheej", "Bakar", "Bandar", "Basheer", "Bassaam", "Bassil", "Bilaal", "Bishr", "Burhaan", "Daamir", "Daawood", "Daif", "Daifallah", "Daleel", "Dhaafir", "Dhaahir", "Dhaakir", "Dhaki", "Dhareef", "Faadi", "Faadil", "Faai Z", "Faaid", "Faaiq", "Faalih", "Faaris", "Faarooq", "Faatih", "Faatin", "Fahd", "Faheem", "Fahmi", "Faisal", "Faraj", "Farajallah", "Fareed", "Farhaan", "Fateen", "Fat'hi", "Fawwaaz", "Fawz", "Fawzi", "Fayyaad", "Fikri", "Fuaad", "Furqaan", "Ghaali", "Ghaalib", "Ghaamid", "Ghaazi", "Ghassaan", "Haafil", "Haajid", "Haamid", "Haani", "Haarith", "Haaroon", "Haashid", "Haashim", "Haatim", "Haazim", "Haitham", "Hakam", "Hamad", "Hamdaan", "Hamdi", "Hamood", "Hamza", "Haneef", "Hanlala", "Hasan", "Hazm", "Hibbaan", "Hilaal", "Hilmi", "Hishaam", "Hudhaifa", "Humaid", "Humaidaan", "Huraira", "Husaam", "Husain", "Husni", "Ibrahim", "Idrees", "Ihaab", "Ikram", "Ilyaas", "Imaad", "Imraan", "Irfaan", "Isaam", "Ishaaq", "Ismad", "Ismaeel", "Iyaad", "Izzaddeen", "Izzat", "Jaabir", "Jaad", "Jaadallah", "Jaarallah", "Jaasim", "Jaasir", "Jafar", "Jalaal", "Jamaal", "Jameel", "Jareer", "Jasoor", "Jawaad", "Jawhar", "Jihaad", "Jiyaad", "Jubair", "Jumail", "Junaid", "Kaalim", "Kaamil", "Kaarim", "Kabeer", "Kaleem", "Kamaal", "Kamaaluddeen", "Kameel", "Kanaan", "Katheer", "Khaalid", "Khairi", "Khaleefa", "Khaleel", "Labeeb", "Luqmaan", "Lutfi", "Luwai", "Ma,Roof", "Maahir", "Maaiz", "Maa'iz", "Maajid", "Maazin", "Mahboob", "Mahdi", "Mahfooz", "Mahmood", "Mahuroos", "Maisara", "Maisoon", "Majdi", "Mamdooh", "Mamoon", "Mansoor", "Marwaan", "Marzooq", "Mashal", "Masood", "Mastoor", "Mawdood", "Mazeed", "Miqdaad", "Miqdaam", "Misfar", "Mishaari", "Moosha", "Mu,Aawiya", "Muaaid", "Muammar", "Mubarak", "Mubashshir", "Mudrik", "Mufeed", "Muhaajir", "Muhammad", "Muhsin", "Muhyddeen", "Mujahid", "Mukarram", "Mukhtaar", "Mundhir", "Muneeb", "Muneef", "Muneer", "Munjid", "Munsif", "Muntasir", "Murshid", "Musaaid", "Mus'ab", "Musaddiq", "Musheer", "Mushtaaq", "Muslih", "Muslim", "Mustaba", "Mutammam", "Mutasim", "Muthanna", "Mutlaq", "Muzammil", "Naadir", "Naaif", "Naaji", "Naasif", "Naasiruddeen", "Naazil", "Naazim", "Nabeeh", "Nabeel", "Nadeem", "Nadheer", "Najeeb", "Najeem", "Naseem", "Naseer", "Nashat", "Nassaar", "Nawaar", "Nawf", "Nawfal", "Nazmi", "Neeshaan", "Nizaam", "Nizaar", "Noori", "Nu'maan", "Numair", "Qaaid", "Qaasim", "Qais", "Quraish", "Qutb", "Raadi", "Raafi", "Raaid", "Raaji", "Raakaan", "Raamiz", "Raashid", "Rabi", "Rafeeq", "Raihaan", "Rajaa", "Rajab", "Ramalaan", "Ramzi", "Rashaad", "Rasheeq", "Rayyaan", "Razeen", "Rida", "Ridwaan", "Rifaah", "Rifat", "Riyaal", "Rushdi", "Ruwaid", "Saabiq", "Saabir", "Saadiq", "Saahir", "Saajid", "Saalih", "Saalim", "Saami", "Saamir", "Sabaah", "Sabri", "Sad", "Sadi", "Sadoon", "Saeed", "Safar", "Safwaan", "Sahl", "Saif", "Sakeen", "Salaah", "Saleel", "Saleem", "Saleet", "Salmaan", "Samir", "Saood", "Saqr", "Shaafi", "Shaaheen", "Shaahir", "Shaakir", "Shaamikh", "Shaamil", "Shabaan", "Shaddaad", "Shafeeq", "Shaheed", "Shaheer", "Shakeel", "Shameem", "Shaqeeq", "Sharaf", "Shawqi", "Shihaab", "Shuaib", "Shujaa", "Shukri", "Shuraih", "Siddeeqi", "Sidqi", "Silmi", "Siraaj", "Sirajuddeen", "Subhi", "Sufyaan", "Suhaib", "Suhail", "Sulaimaan", "Sultan", "Suwailim", "Taaha", "Taahir", "Taaj", "Taajuddeen", "Taalib", "Taamir", "Taariq", "Taiseer", "Talaal", "Talha", "Tameem", "Tammaam", "Taqi", "Tareef", "Tawfeeq", "Tawheed", "Tayyib", "Thaamir", "Thaaqib", "Tufail", "Turki", "Ubaida", "Umair", "Umar", "Unais", "Uqbah", "Usaama", "Uthmaa N", "Uwais", "Waail", "Waatiq", "Waddaah", "Wajdi", "Wajeeb", "Wajeeh", "Waleed", "Waseef", "Waseem", "Wisaam", "Yaasir", "Ya'eesh", "Yahya", "Ya'qoob", "Yoonus", "Yoosuf", "Yusri", "Zaahid", "Zaahir", "Zaaid", "Zaamil", "Zaghlool", "Zaid", "Zaidaan", "Zain", "Zainuddeen", "Zakariyya", "Zaki", "Zameel", "Zayyaan", "Ziyaad", "Zubair", "Zufar", "Zuhair", "Zuraara"],
    ["Adi", "Adi Putera", "Adi Putra", "Adiputera", "Adiputra", "Agung", "Agus", "Ahad", "Andika", "Anuar", "Atan", "Awang", "Baba", "Bachok", "Bagus", "Bambang", "Basuki", "Bayu", "Benderang", "Bestari", "Bijaya", "Bintang", "Biru", "Bongsu", "Budi", "Budiarto", "Bujang", "Bulat", "Che", "Chik", "Danang", "Danial", "Daniel", "Daud", "Daut", "Demak", "Demang", "Deraman", "Deris", "Desa", "Dollah", "Dumadi", "Elias", "Elyas", "Embong", "Fajar", "Gana", "Gombak", "Hamengku", "Haron", "Hijau", "Hitam", "Indera", "Ishak", "Isnin", "Izzat", "Jati", "Jaya", "Jebat", "Jejaka", "Jiwa", "Johan", "Jumaat", "Jusoh", "Kamat", "Kamis", "Kechik", "Kepli", "Kesuma", "Khamis", "Kipli", "Kuning", "Labuh", "Lanang", "Leman", "Lokman", "Lukman", "Luncai", "Mail", "Malim", "Mamat", "Mat", "Megat", "Merdeka", "Muda", "Mulia", "Nerang", "Noh", "Omar", "Osman", "Perang", "Perwira", "Puteh", "Putera", "Putih", "Putra", "Rabu", "Rai", "Raja", "Sabtu", "Sagari", "Sangkara", "Selamat", "Selasa", "Seman", "Senin", "Shuib", "Sugriwa", "Suib", "Sulong", "Sulung", "Suria", "Tanggang", "Taufan", "Teh", "Tempawi", "Teruna", "Tuah", "Uda", "Ujang", "Ungu", "Usop", "Wira", "Yaacob", "Yaakob", "Yaakop", "Yahaya", "Yeop", "Yunos", "Zakaria", "Zulkarnain", "Zulkifli", "Zulkipli"],
]

TH_POOLS = [
    ["Aat", "Aawut", "Adirake", "Akkanee", "Akkarat", "Alak", "Amnuay", "Anada", "Ananada", "Ananda", "Anand", "Annan", "Anon", "Anuia", "Anuman", "Anurak", "Anuthat", "Apichart", "Aran", "Aroon", "Arthit", "Ashwin", "Asnee", "Athiti", "Atid", "Badinton", "Baharn", "Bahn", "Bandasak", "Banjong", "Banlop", "Banlue", "Bannarasee", "Bannarot", "Bannasorn", "Banthorn", "Banwithit", "Banyat", "Banyong", "Bapit", "Barinai", "Barinot", "Baritharn", "Baroma", "Baveethran", "Bawornnon", "Bawornthath", "Bhakdi", "Bhichai", "Bin", "Bodesta", "Boonchu", "Boonma", "Boonpipob", "Boontung", "Brosong", "Buangam", "Budin", "Bunbongkarn", "Bunkit", "Bunyakorn", "Bunyapoo", "Buppakorn", "Burapol", "Burimas", "Burin", "Burit", "Burut", "Cha", "Chai", "Chairat", "Chaisai", "Chaiya", "Chaiyanuchit", "Chaiyo", "Chakan", "Chakrabandhu", "Chakri", "Chalerm", "Chalermchai", "Chaloem", "Chalong", "Changsai", "Channarong", "Chanthara", "Chao", "Chaovalit", "Chaowas", "Charnchai", "Charoen", "Charoensom", "Charong", "Chatalerm", "Chatchalerm", "Chatchawee", "Chatchom", "Chatichai", "Chatri", "Chaturon", "Chavalit", "Chayan", "Chayond", "Cheewaket", "Chennoi", "Chermsak", "Chesda", "Chet", "Chetta", "Chinawoot", "Chiradet", "Chomanan", "Chompoo", "Chon", "Chongrak", "Choochai", "Chuachai", "Chuan", "Chuanchen", "Chuchai", "Chuia", "Chula", "Chulamai", "Churai", "Chuthamani", "Daeng", "Damrong", "Danai", "Danit", "Danunan", "Danusorn", "Daran", "Daranpob", "Darin", "Decha", "Deng", "Denpoom", "Dentharonee", "Dhipyamongkol", "Dilok", "Diloktham", "Disakorn", "Disnadda", "Disorn", "Ditaka", "Dithakar", "Ditt", "Dok", "Dolrit", "Dolsook", "Dorn", "Duchanee", "Emjaroen", "Erawan", "Fah", "Fufanwonich", "Gee", "Hainad", "Hanuman", "Hiran", "Intradit", "Ittiporn", "Jaidee", "Jao", "Jarunsuk", "Jatukamramthep", "Jaturun", "Jayavarman", "Jessupha", "Jettrin", "Jirasak", "Jutharat", "Kaan", "Kaandit", "Kacha", "Kamalakorn", "Kamalanan", "Kamalat", "Kamik", "Kamnan", "Kamolpob", "Kamolpoo", "Kamut", "Kan", "Kananat", "Kanaporn", "Kanasanan", "Kanda", "Kandad", "Kanin", "Kanisorn", "Kankawee", "Kanok", "Kanokpol", "Kantapol", "Kantapong", "Kantayot", "Kantharat", "Kanthee", "Kanthorn", "Kantinan", "Kantitat", "Kantsak", "Kantsom", "Kanut", "Kapp", "Karan", "Karanyapat", "Karin", "Karit", "Karmatha", "Karn", "Karom", "Kasan", "Kasem", "Kasemchai", "Kasemsan", "Kasidid", "Kasin", "Kasom", "Kate", "Kathawut", "Kavi", "Kawee", "Kawin", "Kawinpob", "Keerati", "Keetau", "Khakanang", "Khanti", "Khattiya", "Khem", "Khemanan", "Khematat", "Khematin", "Khemin", "Khemkhaeng", "Khun", "Khunpol", "Khunsoek", "Kiet", "Kiettinonnapat", "Kiettisuk", "Kimhan", "Kirakorn", "Kit", "Kitsakan", "Kitsakorn", "Kitt", "Kitti", "Kittibun", "Kittichai", "Kittichat", "Kittikawin", "Kittikchorn", "Kittikorn", "Kittinai", "Kittinan", "Kittipob", "Kittipon", "Kittipoom", "Kittiporn", "Kittipot", "Kittisak", "Kittitat", "Kittithorn", "Kittiwin", "Kla", "Klahan", "Kob", "Kolatee", "Komalat", "Komn", "Kongbej", "Kongkidakorn", "Kongpob", "Kongsampong", "Konthee", "Konthorn", "Koradol", "Korakod", "Koran", "Korapoo", "Korasut", "Koratak", "Korn", "Kornballop", "Kot", "Kovit", "Krairawee", "Kraisee", "Kraisingha", "Kraiwin", "Krarayoon", "Kriangsak", "Kriengsak", "Kris", "Krisik", "Krit", "Krita", "Kritsada", "Krittameth", "Krittanoo", "Krittapat", "Krittapot", "Krittayot", "Krittin", "Krittinai", "Krittithee", "Kukrit", "Kulit", "Kulpat", "Kulturn", "Kunach", "Kunanan", "Kunn", "Kunnthorn", "Kusa", "Kusum", "Kutsa", "Kwanchai", "Kwanjai", "Lam", "Lamom", "Lamon", "Lap", "Lek", "Loesan", "Lui", "Luk", "Maha", "Malian", "Maliwan", "Manee", "Manitho", "Mee", "Metananda", "Mok", "Mokkhavesa", "Molthisok", "Mongkut", "Monyakul", "Muoi", "Nadee", "Nak", "Nakaret", "Nakarin", "Nanthapob", "Nanthayot", "Nanthit", "Nantin", "Nantipat", "Nantiworn", "Napan", "Napat", "Napatthorn", "Napon", "Narai", "Naris", "Narisa", "Narong", "Narongrit", "Narongwit", "Naruerong", "Naruesorn", "Nat", "Natee", "Nathawat", "Nattadanai", "Nattakamol", "Nattakan", "Nattanai", "Nattanan", "Nattanon", "Nattapat", "Nattapon", "Nattaron", "Nattasit", "Nattasom", "Nattasut", "Nattawat", "Nattaworn", "Nattayot", "Natthapong", "Natthawut", "Nawanthorn", "Nawat", "Nawatkorn", "Nawin", "Nekk", "Net", "Netithorn", "Netiwit", "Ngam", "Ngoen", "Nibun", "Nikom", "Nikon", "Nimman", "Nimmit", "Nintau", "Nipaat", "Nipat", "Niphon", "Nipit", "Nipitpon", "Nipon", "Nipun", "Niran", "Nirawit", "Nirin", "Nirund", "Nissorn", "Nit", "Nithan", "Nithikorn", "Nithit", "Nithoon", "Nitithorn", "Nitthan", "Nitthon", "Niwat", "Niwit", "Niyom", "Nodthakorn", "Noi", "Non", "Nongchai", "Nongkhai", "Nonpawit", "Nontapan", "Nontawat", "Nontiyut", "Nopjira", "Noppadon", "Noppadorn", "Noppakorn", "Noppasin", "Noppathee", "Noppawin", "Norachai", "Norrapan", "Norrapon", "Norrathee", "Norrawee", "Norraworn", "Nuananong", "Nuengnimman", "Nugoon", "Nui", "Nung", "Nut", "Obb", "Olan", "Osathee", "Othong", "Paan", "Paanthath", "Pairat", "Pairote", "Paitoon", "Pakhdi", "Palat", "Pamut", "Pan", "Panas", "Panat", "Panithi", "Pann", "Pannathath", "Pannathorn", "Pannawat", "Panthorn", "Papangkorn", "Paparn", "Papawin", "Papob", "Papon", "Paponsan", "Paponthanai", "Paponthee", "Paradorn", "Parama", "Paraman", "Paramat", "Paramendr", "Paranat", "Parat", "Parin", "Parit", "Parnchand", "Paron", "Parun", "Pasan", "Pasat", "Pasut", "Pathanin", "Pathapee", "Pathit", "Patipon", "Patt", "Pattama", "Pawaret", "Pawarit", "Pawaritsorn", "Pawarut", "Pawat", "Paween", "Pawin", "Pawit", "Pawornruj", "Payut", "Pet", "Petch", "Petchara", "Petchra", "Phaibun", "Phaithoon", "Phanumas", "Phara", "Phassakorn", "Phatra", "Phatson", "Phet", "Phichai", "Phichit", "Phinihan", "Phisan", "Phongsak", "Phraisong", "Phueng", "Phuri", "Phya", "Pichai", "Pichit", "Pidok", "Pira", "Piya", "Piyabutr", "Piyapat", "Piyapon", "Piyatat", "Piyawat", "Ponggool", "Pongkun", "Pongpanet", "Pongpob", "Pongrit", "Pongsom", "Pongtham", "Pra", "Pracha", "Prachuab", "Prakit", "Prakorb", "Pralop", "Pramanat", "Pramod", "Pramoj", "Pramon", "Pran", "Pranai", "Pranon", "Pranop", "Prapaan", "Prapan", "Prapawit", "Prasong", "Prasopchai", "Pravat", "Praves", "Prawanwit", "Prawee", "Praween", "Praya", "Prayut", "Preet", "Prem", "Pricha", "Prid", "Pridi", "Prisna", "Pritsadee", "Pritsanee", "Proi", "Pu", "Puenthai", "Puran", "Puttipat", "Rachotai", "Raegan", "Rajanon", "Rak", "Rama", "Rand", "Rangsan", "Rangsiman", "Ratanankorn", "Ratri", "Ratsami", "Rawee", "Ritthirong", "Ronnapee", "Runrot", "Sajja", "Sakchai", "Sakda", "Samak", "Sampan", "Samyan", "Sanan", "Sanouk", "Santichai", "Sanun", "Sap", "Saranyu", "Sarathoon", "Sarawong", "Sarawut", "Sarit", "Sarut", "Sataheep", "Satayu", "Satra", "Satrud", "Savit", "Sawai", "Sawat", "Seni", "Seri", "Si", "Siam", "Siddhi", "Sin", "Singnum", "Sinn", "Snoh", "Som", "Sombat", "Somchai", "Somchair", "Somchith", "Somdej", "Somdetch", "Sompron", "Somsak", "Somwang", "Son", "Sonchai", "Songgram", "Songpob", "Songpole", "Songwut", "Soo", "Sook", "Sophuk", "Srimuang", "Staporn", "Su", "Suchin", "Suchinda", "Sud", "Suda", "Sudarak", "Suk", "Sulak", "Sum", "Sumatra", "Sunan", "Suntarankul", "Sunti", "Sunya", "Sup", "Supachai", "Suphatra", "Suphayok", "Supoj", "Supp", "Sura", "Surasak", "Surat", "Surin", "Suriwongse", "Suriyawong", "Sutep", "Suthep", "Suttipong", "Taan", "Tadpol", "Tadpong", "Tadsuang", "Tadthep", "Tadthon", "Taeng", "Tai", "Tak", "Takdanai", "Taksin", "Tam", "Tamnurath", "Tanakrit", "Tangpanitharn", "Tanit", "Tanupat", "Tanusorn", "Tanutam", "Tapp", "Tappasan", "Taran", "Tarrin", "Tassapon", "Tau", "Taweepak", "Taweerat", "Tayakorn", "Tayut", "Teepakorn", "Teepth", "Teera", "Tep", "Teptath", "Thahan", "Thaklaew", "Thammanit", "Thammaraja", "Thammasorn", "Thampapon", "Thampon", "Thamwat", "Thanaboon", "Thanadol", "Thanadun", "Thanalop", "Thanandorn", "Thananop", "Thanapon", "Thanapoom", "Thanarat", "Thanat", "Thanatat", "Thanawan", "Thanawat", "Thanawin", "Thanayut", "Thanee", "Thanetpol", "Thanid", "Thanik", "Thanin", "Thanit", "Thanom", "Thanut", "Thanwa", "Thanya", "Thapthim", "Tharathep", "Tharathorn", "Tharit", "Tharn", "Thath", "Thawan", "Thawanya", "Thawi", "Thawin", "Thawit", "Thayot", "Theema", "Theepob", "Theera", "Theeradon", "Theerameth", "Theeranai", "Theeranop", "Theerapat", "Theerapatpong", "Theerat", "Theeratham", "Theeratorn", "Theerit", "Theerut", "Theesud", "Theethath", "Thinnakorn", "Thipok", "Thira", "Thirakun", "Thiramon", "Thiranai", "Thiraput", "Thirdpong", "Thith", "Thiti", "Thitipan", "Thitisan", "Thitisorn", "Thitiwat", "Thitiwut", "Thongchai", "Thongkon", "Thoranan", "Thorm", "Thorn", "Thornthep", "Thuanthong", "Thurdchai", "Thuwanan", "Ti", "Tikatath", "Tiloka", "Ting", "Tinn", "Tinnakiet", "Tinnakit", "Tinnakorn", "Tinnapat", "Tinnapob", "Tiron", "Tisorn", "Tiwat", "Ton", "Tong", "Tongkanlong", "Tonnakorn", "Tosanakorn", "Totsakan", "Toy", "Trai", "Traikun", "Traipob", "Traipoom", "Traitod", "Trat", "Trin", "Trinai", "Trintawat", "Tuksin", "Tulathorn", "Ubol", "Udom", "Unakan", "Uthai", "Varunvirya", "Vessandan", "Vichit", "Vidura", "Virote", "Vit", "Vitaya", "Vitchu", "Vithoon", "Vuthisit", "Warun", "Wasan", "Wasi", "Watchara", "Wattana", "Wayupak", "Weera", "Winai", "Wiset", "Witsanunat", "Wittaya", "Witthawat", "Witthaya", "Wongsawk", "Worrawut", "Xuwicha", "Yai", "Yhukon", "Yindee", "Yod", "Yongyuth", "Yuthakon"],
    ["Adulet", "Ahunai", "Akradej", "Amornchantanakorn", "Apichart", "Ariyanuntaka", "Aromdee", "Atchariyaboonyong", "Atitarn", "Banruerit", "Benjawan", "Bhirombhakdi", "Boonliang", "Boonmee", "Boripat", "Bunnag", "Bunyasarn", "Chadee", "Chaipatana", "Chaipoowapat", "Chaiprasit", "Chaisurivirat", "Chaiyachue", "Chaiyasan", "Chaiyawan", "Chakrabonse", "Chalerm", "Chalor", "Chamlong", "Chamroon", "Chanpakdee", "Chansiri", "Charanachitta", "Charoenkul", "Chatwilai", "Chearavanont", "Cheenchamras", "Chirathivat", "Choonhavan", "Choonhavon", "Choosak", "Chuasiriporn", "Chumphorn", "Chuthathep", "Chutimant", "Dabaransi", "Dahkling", "Dajpaisarn", "Damrongsak", "Darawan", "Diskul", "Ekaluck", "Gason", "Hitapot", "Honghannarong", "Iemtadanai", "Inchaieur", "Inchareon", "Jainukul", "Janpong", "Jatusripitak", "Jetatikarn", "Jetjirawat", "Jivacate", "Juntasa", "Jurangkool", "Kachornsak", "Kadesadayurat", "Kaewburesai", "Kaewmanee", "Kammana", "Kamwilaisak", "Kanjanapas", "Kantawong", "Kaouthai", "Kasamsun", "Kasemsarn", "Kattiya", "Kawrungruang", "Keacham", "Kedmanee", "Khadpo", "Khemanich", "Khumpai", "Khuntilanont", "Kitjakarn", "Klinpraneet", "Kongkatitum", "Kongpaisarn", "Kongsangchai", "Kosaisook", "Kraiputra", "Kulawanit", "Kunakorn", "Kunchai", "Kurusarttra", "Kurusatienkit", "Kwaigno", "Lamwilai", "Larpthawornkiet", "Leekpai", "Leekpie", "Leelapun", "Leeyao", "Lekcharuthas", "Lertkunakorn", "Limthongkul", "Luang", "Mahagitsiri", "Maleenon", "Maleenont", "Maneerattana", "Meesang", "Monkoltham", "Montri", "Mookjai", "Nakpradith", "Nantakarn", "Narkbunnum", "Narkhirunkanok", "Narongdid", "Nimitwanitch", "Niratpattanasai", "Nitaya", "Nitpattanasai", "Noppachorn", "Ornlamai", "Ornwimol", "Pachrapa", "Paireerak", "Paithoonbuathong", "Palapol", "Palathai", "Panichwit", "Panomyaong", "Panyarachun", "Paowsong", "Parnpradub", "Parnthep", "Parnthong", "Patalung", "Phatipatanawong", "Phornprapha", "Phrompan", "Pibul", "Pimolkittikool", "Pinthong", "Plainukool", "Plaphol", "Pongchandaj", "Pongsak", "Pongsanam", "Ponhpaiboon", "Pookusuwan", "Poolvaraluck", "Poonlarp", "Pornpipatpong", "Pradchaphet", "Prapanpoj", "Prapass", "Praphasirirat", "Prasarttong", "Prasongsanti", "Prateung", "Prempree", "Prinya", "Prugsanapan", "Puarborn", "Pumpihon", "Puntasrima", "Punyawong", "Pureesrisak", "Putrie", "Rardchawat", "Ratana", "Ratanarak", "Rattanakosin", "Rattanapong", "Rojjanasukchai", "Rojumanong", "Saenamuang", "Sakdathorn", "Samenem", "Sangsorn", "Sangwit", "Sansurin", "Santisakul", "Sanya", "Saowaluk", "Sasiprapa", "Sathianthai", "Sawasdipon", "Sepsook", "Shimma", "Shinawatra", "Sindudeja", "Singhapat", "Singharattanapan", "Sintawichai", "Sinthudecha", "Sirishumsaeng", "Sirisopa", "Siriwanich", "Sitdhirasdr", "Sivaraksa", "Somwan", "Songprawati", "Souvanatong", "Srichure", "Sripituksakul", "Sriroj", "Srisai", "Srisati", "Sriwarunyu", "Sudham", "Sukbunsung", "Suksabaijai", "Sundaravej", "Sunthorn", "Suntornnitikul", "Suparat", "Supasawat", "Supitayaporn", "Suppamongkon", "Suprija", "Supsampantuwongse", "Suramongkol", "Sutabuhr", "Sutasanachinda", "Suttikul", "Suttirat", "Tanasugarn", "Tangwongsan", "Tansoongnen", "Tantasatityanon", "Tawisuwan", "Temirak", "Terdsak", "Thabchumpon", "Thaibangouy", "Thanasukolwit", "Thanwareth", "Thaugsuban", "Thongthang", "Thumying", "Tinsulaananda", "Tinsulanonda", "Tomson", "Tongproh", "Traivut", "Trivisvavet", "Tuntayakul", "Udomprecha", "Vanich", "Veerapol", "Vejjajiva", "Vijitpongpun", "Vilailuck", "Vipavakit", "Visalyaputra", "Wattanapanit", "Wattanasin", "Wechsupaporn", "Wichasak", "Willapana", "Wisetkaew", "Wongkrachang", "Wongrutiyan", "Wongsawat", "Wongsuwon", "Yodsuwan", "Yongchaiyudh", "Yongchaiyuth", "Yoobamroong", "Yoonim", "Yoovidhya", "Yubamrung", "Yuvaves"],
]

BD_POOLS = [
    ["Aalok", "Aashish", "Aashutosh", "Abhijeet", "Abhijit", "Abhik", "Abhimanuya", "Abhimanya", "Abhirup", "Abhoy", "Abhra", "Achintya", "Adler", "Aghor", "Ajeet", "Ajit", "Ajoy", "Akhil", "Akshay", "Akshaya", "Akshya", "Alok", "Alokendra", "Amal", "Amar", "Amit", "Amitaabh", "Amitabh", "Amitabha", "Amitava", "Amiya", "Amolik", "Ananda", "Anik", "Anil", "Aniq", "Anirudha", "Anirvan", "Anjuman", "Anmol", "Anoop", "Anshumaan", "Anshuman", "Anupam", "Anuraag", "Anurag", "Apoorva", "Apurba", "Apurva", "Ardhendu", "Arjun", "Arka", "Arnab", "Arpan", "Arun", "Asheesh", "Ashish", "Ashok", "Ashutosh", "Asis", "Asok", "Asotosa", "Aswinikumar", "Atul", "Baadal", "Badal", "Baldeb", "Balendra", "Balinder", "Bankimchandra", "Banshi", "Banshidhar", "Banshilal", "Bansi", "Bansidhar", "Bansilal", "Basant", "Basil", "Benoy", "Bharat", "Bhashkar", "Bhaskor", "Bhavani", "Bhola", "Bholanath", "Bhoopendra", "Bhubaneswar", "Bhudeb", "Bihari", "Biharilal", "Biju", "Bimal", "Biman", "Binod", "Bipin", "Birendra", "Birendramohan", "Bishnu", "Bishwa", "Bishwanath", "Biswajeet", "Bitan", "Brajamohan", "Brajmohan", "Brijamohan", "Brijmohan", "Buddhadeb", "Chaaruchandra", "Chaitan", "Chakradhar", "Chakrapaani", "Chaman", "Chamanlal", "Champabati", "Champavati", "Chandan", "Chandra", "Chandrabhan", "Chandrachur", "Chandragupt", "Chandrahaas", "Chandrakiran", "Chandrakishore", "Chandrakumar", "Chandramauli", "Chandramohan", "Chandran", "Chandranath", "Chandraprakaash", "Chandraprakash", "Chandrashekar", "Chandrashekhar", "Chandravadan", "Charuchandra", "Chaten", "Chayan", "Chetan", "Chinmay", "Chintan", "Chirakumar", "Chittaranjan", "Deb", "Debabrata", "Debashis", "Debashish", "Debendra", "Debendranath", "Deepak", "Deepankar", "Deependra", "Deependu", "Deepesh", "Deeptendu", "Deeptimay", "Deeptimoy", "Dev Kumar", "Devadas", "Devakumar", "Devdas", "Deveedaas", "Deveeprasad", "Devendranath", "Devesh", "Devidaas", "Devidas", "Deviprasad", "Dheerandra", "Dheerendra", "Dhir", "Dhirendra", "Dhirendro", "Dinabandhu", "Dinesh", "Dipankar", "Dipen", "Dipendra", "Dipesh", "Diptendu", "Dwaraka", "Dwarakaa", "Dwarka", "Dwarka Nath", "Dwarkanath", "Dwijendra", "Dwijendralal", "Dwijendranath", "Dwijesh", "Eekalabya", "Ekalavya", "Ekambar", "Eknath", "Faalgun", "Falgu", "Falgun", "Fanibhusan", "Fanish", "Gadhar", "Gagan", "Gajendra", "Gajendranath", "Ganesh", "Gangesh", "Gaurav", "Gaureeshankar", "Gaurinandan", "Gaurishankar", "Gautam", "Gautama", "Girish", "Gobardhan", "Gobinda", "Gopaal", "Gopal", "Gopalgobinda", "Gopichand", "Gour", "Gourab", "Gourinandan", "Gourishankar", "Goutam", "Guru", "Gurupada", "Hari", "Harihar", "Harit", "Harsh", "Harsha", "Hem", "Hemanga", "Hemchandra", "Heramba", "Herambwa", "Himadri", "Himaghana", "Himanish", "Hiran", "Hiranmay", "Hiranmaya", "Hrishab", "Hrishabh", "Indra", "Indrajit", "Indranil", "Indrashis", "Indrashish", "Ishwar", "Jagadish", "Jagadisha", "Jagannath", "Jagat", "Jagdish", "Jaidev", "Jaladhar", "Jatindra", "Jatindranath", "Jay", "Jayanta", "Jayashish", "Jaydeb", "Joy", "Kailash", "Kamal", "Lalit", "Malay", "Mihir", "Milan", "Mithun", "Nayan", "Nikhil", "Pabok", "Parth", "Partho", "Phanish", "Pranab", "Pranav", "Ramesh", "Rishabh", "Roshan", "Sanjay", "Satyajeet", "Satyajit", "Satyen", "Shaan", "Shantanu", "Shisheer", "Shishir", "Shubhang", "Sisir", "Som", "Som Nath", "Somu", "Sonu", "Subhash", "Sudeep", "Sudip", "Suresh", "Swapnil", "Tapas", "Utpal", "Vikrant", "Vinod", "Virendra", "Vishwajeet", "Vishwajit", "Vishwanath", "Vivek"],
    ["Abed", "Abhedananda", "Acharya", "Acharyya", "Adhikari", "Aich", "Alam", "Alim", "Asad", "Asharaful", "Azam", "Babaji", "Bachchan", "Bachchu", "Bagchi", "Baidya", "Baij", "Bakshi", "Banarje", "Bandopadhyay", "Bandyopadhyay", "Banerjee", "Bardhan", "Barkat", "Barua", "Basak", "Basu", "Begum", "Bhaduri", "Bhanja", "Bharadwaj", "Bhattacharya", "Bhattacharyya", "Bhonda", "Bhowmick", "Bhuiyan", "Bisharad", "Biswas", "Boral", "Bose", "Brahmachari", "Brahmananda", "Brata", "Buksh", "Chakrabarti", "Chakrabarty", "Chakraborty", "Chakravarty", "Chakravorty", "Chakrobarty", "Chandra", "Chatterjee", "Chattopadhyay", "Chaudhuri", "Chinmoy", "Choudhry", "Choudhury", "Chowdhury", "Chowdury", "Dabaji", "Dam", "Das", "Dasgupta", "Datta", "Debnath", "Debroy", "Devi", "Dey", "Dinda", "Dutt", "Dutta", "Gain", "Gangopadhyay", "Ganguli", "Ganguly", "Gayen", "Ghani", "Ghatak", "Ghose", "Ghosemajumder", "Ghosh", "Ghoshal", "Giri", "Goswami", "Guha", "Guhathakurta", "Gupta", "Hamid", "Haque", "Hazra", "Hore", "Hossain", "Huq", "Jain", "Jatin", "Joyanto", "Kabir", "Kalyanpur", "Kar", "Karim", "Karmakar", "Khan", "Khanum", "Khuro", "Kivaraj", "Kotal", "Kriplani", "Kumar", "Lahiri", "Latif", "Lohani", "MAmun", "Magsaysay", "Mahalanabis", "Mahalanobis", "Maharaj", "Mahasaya", "Mahmud", "Maitra", "Maity", "Maji", "Majumdar", "Majumder", "Malakar", "Mallick", "Mandal", "Manwar", "Matri", "Mazumdar", "Mazumder", "Miah", "Mirza", "Mitra", "Mokammel", "Momen", "Mondal", "Muhkerjee", "Mukerjea", "Mukerji", "Mukharji", "Mukherjee", "Mukherji", "Mukhopadhyay", "Mukhopdadhyay", "Mullick", "Munindra", "Murshid", "Musa", "Nabi", "Nag", "Nagari", "Nagchaudhuri", "Naidu", "Nandi", "Nandy", "Nasrin", "Nazimuddin", "Niyogi", "Ojha", "Osmani", "Pal", "Panja", "Paramahamsa", "Parveen", "Phonte", "Prabhupada", "Pramanick", "Pramanik", "Pyne", "Qamar", "Quadir", "Raha", "Rahaman", "Rahman", "Rai", "Raihan", "Rakib", "Rani", "Ranjan", "Rashmoni", "Ray", "Raychaudhuri", "Roy", "Sagnik", "Saha", "Salimullah", "Samad", "Sana", "Sanu", "Sanyal", "Sarasvati", "Saraswat", "Sarkar", "Sasmal", "Sastri", "Satyananda", "Sayeed", "Sekhar", "Sen", "Sengupta", "Sett", "Shahidullah", "Shaikh", "Shankar", "Sharma", "Shastri", "Shekhar", "Shome", "Shonku", "Sikdar", "Sil", "Singh", "Sinha", "Siraj", "Sircar", "Sobhan", "Som", "Sorcar", "Suhrawardy", "Sumon", "Tagore", "Talukdar", "Thakur", "Thakurta", "Uddin", "Vibhushan", "Vidyabhusan", "Vidyasagar", "Vivekananda", "Waddedar", "Yagnik", "Yunus", "Zia"],
]


def sanitize_pool(items):
    """Return deduplicated non-empty entries without hyphens or commas."""
    cleaned = []
    seen = set()
    for item in items:
        if not isinstance(item, str):
            continue
        val = " ".join(item.strip().split())
        if not val or "-" in val or "," in val:
            continue
        if not any(ch.isalpha() for ch in val):
            continue
        key = val.lower()
        if key not in seen:
            seen.add(key)
            cleaned.append(val)
    return tuple(cleaned)


def build_clean_pools(raw_pools):
    return tuple(sub for sub in (sanitize_pool(p) for p in raw_pools) if sub)


CLEAN_MY_POOLS = build_clean_pools(MY_POOLS)
CLEAN_TH_POOLS = build_clean_pools(TH_POOLS)
CLEAN_BD_POOLS = build_clean_pools(BD_POOLS)


def load_rockyou_pool():
    """Create cleaned password list if needed and load it into memory once."""
    if not os.path.exists(CLEAN_ROCKYOU):
        print("[*] No cleaned list found. Starting processing rockyou.txt...")
        if not os.path.exists(INPUT_ROCKYOU):
            print(f"[-] Error: Original file {INPUT_ROCKYOU} not found!")
            print("[-] Fallback mode: synthetic password generation only.")
            return ()

        os.makedirs(os.path.dirname(CLEAN_ROCKYOU), exist_ok=True)
        valid_passwords = set()

        with open(INPUT_ROCKYOU, "r", encoding="latin-1") as f_in:
            for line in f_in:
                pwd = line.strip()
                if len(pwd) < MIN_LENGTH or len(pwd) > MAX_LENGTH:
                    continue
                if REQUIRE_DIGIT and not any(c.isdigit() for c in pwd):
                    continue
                if REQUIRE_ALPHA and not any(c.isalpha() for c in pwd):
                    continue
                valid_passwords.add(pwd)

        with open(CLEAN_ROCKYOU, "w", encoding="latin-1", newline="\n") as f_out:
            for pwd in sorted(valid_passwords):
                f_out.write(pwd + "\n")

        print(f"[+] RockYou cleaned! Unique strong passwords saved: {len(valid_passwords):,}")

    try:
        with open(CLEAN_ROCKYOU, "r", encoding="latin-1") as f:
            passwords = [line.strip() for line in f if line.strip()]
        return tuple(passwords)
    except Exception as exc:
        print(f"[-] Warning: Failed to read {CLEAN_ROCKYOU}: {exc}")
        return ()


def generate_random_dob():
    start_date = date(1995, 1, 1)
    end_date = date(2004, 12, 28)
    days_between = (end_date - start_date).days
    return (start_date + timedelta(days=random.randint(0, days_between))).strftime("%d/%m/%Y")


def generate_phone(region):
    if region == "MY":
        return f"1138{random.randint(100000, 999999)}"
    if region == "BD":
        return f"123674{random.randint(1000, 9999)}"
    return f"6163{random.randint(10000, 99999)}"


def enforce_password_criteria(pwd):
    chars = [c for c in pwd if not c.isspace()]

    if len(chars) < MIN_LENGTH:
        chars.extend(random.choices(string.ascii_letters + string.digits, k=MIN_LENGTH - len(chars)))

    if len(chars) > MAX_LENGTH:
        chars = chars[:MAX_LENGTH]

    if len(chars) >= 3:
        if not any(c.isupper() for c in chars):
            chars[0] = random.choice(string.ascii_uppercase)
        if not any(c.islower() for c in chars):
            chars[1] = random.choice(string.ascii_lowercase)
        if not any(c.isdigit() for c in chars):
            chars[-1] = random.choice(string.digits)

    return "".join(chars)


def get_password(rockyou_pool):
    pwd = ""
    if rockyou_pool and random.choice([True, False]):
        pwd = random.choice(rockyou_pool)

    if not pwd:
        lower = "".join(random.choice(string.ascii_lowercase) for _ in range(random.randint(6, 8)))
        nums = "".join(random.choice(string.digits) for _ in range(4))
        pwd = lower + nums

    return enforce_password_criteria(pwd)


def generate_human_string(base_name, min_len=3, max_len=15):
    clean = "".join(
        c for c in base_name.lower()
        if c in string.ascii_lowercase or c in string.digits
    )
    if not clean:
        clean = "user"

    suffix_type = random.choice(["digits", "mixed", "year"])
    if suffix_type == "digits":
        suffix = str(random.randint(10, 999))
    elif suffix_type == "mixed":
        chars = "".join(random.choice(string.ascii_lowercase) for _ in range(2))
        suffix = f"{chars}{random.randint(1, 99)}"
    else:
        suffix = str(random.choice([random.randint(80, 99), random.randint(1985, 2005)]))

    max_suffix_len = max(0, max_len - 2)
    suffix = suffix[:max_suffix_len]
    max_base_len = max(1, max_len - len(suffix))
    result = f"{clean[:max_base_len]}{suffix}"

    if len(result) < min_len:
        result = result.ljust(min_len, random.choice(string.digits))

    return result[:max_len]


def pick_name_pair(region, pools):
    if region == "MY":
        chosen_pool = random.choice(pools)
        fname = random.choice(chosen_pool)
        lname = random.choice(chosen_pool)
        return fname, lname

    fname = random.choice(pools[0])
    lname = random.choice(pools[1] if len(pools) > 1 else pools[0])
    return fname, lname


def build_filename(region, idx):
    if region == "MY":
        return f"OZ MY {idx}.txt"
    if region == "TH":
        return f"OZ TH OW {idx}.txt"
    return f"{idx} BD OW.txt"


def generate_files(region, start_index, count, save_path, rockyou_pool):
    domains = ("proton.me", "protonmail.com")

    if region == "MY":
        pools = CLEAN_MY_POOLS
    elif region == "BD":
        pools = CLEAN_BD_POOLS
    else:
        pools = CLEAN_TH_POOLS

    os.makedirs(save_path, exist_ok=True)

    for i in range(count):
        idx = start_index + i
        dob = generate_random_dob()
        fname, lname = pick_name_pair(region, pools)
        phone = generate_phone(region)
        pwd = get_password(rockyou_pool)

        login = generate_human_string(random.choice((fname, lname)), min_len=3, max_len=15)
        email_prefix = generate_human_string(random.choice((fname, lname)), min_len=5, max_len=20)
        email = f"{email_prefix}@{random.choice(domains)}"

        filename = build_filename(region, idx)
        file_full_path = os.path.join(save_path, filename)

        content = f"{dob}\n\n{fname}\n{lname}\n\n{phone}\n\n{pwd}\n{login}\n{email}\n"

        with open(file_full_path, "w", encoding="utf-8") as f:
            f.write(content)
        print(f"Generated: {file_full_path}")


def parse_args(argv):
    parser = argparse.ArgumentParser(description="Generate synthetic ML test profiles.")
    parser.add_argument("region", nargs="?", default="MY", help="Region code: MY, TH, or BD")
    parser.add_argument("start_index", nargs="?", type=int, default=1, help="Starting index")
    parser.add_argument("count", nargs="?", type=int, default=10, help="Number of files to generate")
    parser.add_argument("-o", "--out", default=DEFAULT_SAVE_PATH, help="Output directory")
    return parser.parse_args(argv)


if __name__ == "__main__":
    args = parse_args(sys.argv[1:])
    region = args.region.upper()

    if region not in ("MY", "TH", "BD"):
        print("Invalid region! Use MY, TH or BD.")
        sys.exit(1)

    if args.count < 1:
        print("Count must be at least 1.")
        sys.exit(1)

    rockyou_pool = load_rockyou_pool()

    print(f"\nStarting {region} generation: {args.count} profiles from index {args.start_index}...")
    generate_files(region, args.start_index, args.count, args.out, rockyou_pool)
    print("\nDone!")