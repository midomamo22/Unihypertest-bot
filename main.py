from email.mime import text
from multiprocessing.util import info

import textwrap
from pydoc import doc
from tkinter import PhotoImage

from tabulate import tabulate

import telebot
from telebot import types
from urllib3.util import url

bot = telebot.TeleBot("8670923637:AAEU9QGLiXg6PKy9IQSP2r0iaIe5DpQaCI0")
# основной список
@bot.message_handler()
def start(message):
    markupx = types.InlineKeyboardMarkup()
    btnx1 = types.InlineKeyboardButton ('🇸🇾 عربي', callback_data= 'arabic')
    btnx2 = types.InlineKeyboardButton('English 🇺🇸', callback_data='English')
    markupx.row (btnx1, btnx2)
    btnx3 = types.InlineKeyboardButton('Руский 🇷🇺', callback_data='Russian')
    btnx4 = types.InlineKeyboardButton('French 🇫🇷', callback_data='French')
    markupx.row(btnx3, btnx4)
    bot.send_message(message.chat.id, "Choose your language 🌍", reply_markup=markupx)

@bot.callback_query_handler(func=lambda callback: True)
def callback_message(callback):
   #arabic
    if callback.data == 'arabic':
        markupa = types.InlineKeyboardMarkup()
        btna1 = types.InlineKeyboardButton('الدراسة في جمهورية بيلاروسيا 🇧🇾', callback_data='edubel')
        markupa.row(btna1)
        btna2 = types.InlineKeyboardButton('نحن على وسائل التواصل الإجتماعي', callback_data='social media')
        markupa.row(btna2)
        btna3 = types.InlineKeyboardButton('تواصل معنا', url='https://wa.me/message/2552FHKOBKBYH1')
        markupa.row(btna3)
        bot.send_message(callback.message.chat.id, 'مرحباً!ً اهلا بك في شركة يوني هايبر! 🙌  ', reply_markup=markupa)
   #en
    elif callback.data == 'English':
        markupe = types.InlineKeyboardMarkup()
        btne1 = types.InlineKeyboardButton('Studying in the Republic of Belarus 🇧🇾', callback_data='edubel en')
        markupe.row(btne1)
        btne2 = types.InlineKeyboardButton('We are on social media', callback_data='social media')
        markupe.row(btne2)
        btne3 = types.InlineKeyboardButton('Contact us', url='https://wa.me/message/2552FHKOBKBYH1')
        markupe.row(btne3)
        bot.send_message(callback.message.chat.id, 'Hello! Welcome to UniHyper! 🙌', reply_markup=markupe)
    # ru
    elif callback.data == 'Russian':
        markupr = types.InlineKeyboardMarkup()
        btnr1 = types.InlineKeyboardButton('Обучение в Республике Беларусь 🇧🇾', callback_data='edubel ru')
        markupr.row(btnr1)
        btnr2 = types.InlineKeyboardButton('Мы в социальных сетях', callback_data='social media')
        markupr.row(btnr2)
        btnr3 = types.InlineKeyboardButton('Свяжитесь с нами', url='https://wa.me/message/2552FHKOBKBYH1')
        markupr.row(btnr3)
        bot.send_message(callback.message.chat.id, 'Привет! Добро пожаловать в компанию UniHyper! 🙌', reply_markup=markupr)
    #Fr
    elif callback.data == 'French':
        markupf = types.InlineKeyboardMarkup()
        btnf1 = types.InlineKeyboardButton('Étudier en République de Biélorussie 🇧🇾', callback_data='edubel fr')
        markupf.row(btnf1)
        btnf2 = types.InlineKeyboardButton('Nous sommes sur les réseaux sociaux.', callback_data='social media')
        markupf.row(btnf2)
        btnf3 = types.InlineKeyboardButton('Contactez-nous', url='https://wa.me/message/2552FHKOBKBYH1')
        markupf.row(btnf3)
        bot.send_message(callback.message.chat.id, 'Bonjour ! Bienvenue chez UniHyper ! 🙌', reply_markup=markupf)
#social media
    elif callback.data == 'social media':
        markup1 = types.InlineKeyboardMarkup()
        btn4 = types.InlineKeyboardButton('Instagram 📱', url='https://www.instagram.com/unihyper_education/')
        btn5 = types.InlineKeyboardButton('Telegramm 📱', url='https://t.me/unihyper_public_chat')
        markup1.row(btn4, btn5)
        btn6 = types.InlineKeyboardButton('Tik-Tok 📱', url='https://www.tiktok.com/@unihyper_edu?is_from_webapp=1&sender_device=pc')
        btn7 = types.InlineKeyboardButton('Facebook 📱', url='https://www.facebook.com/share/1Cags8MM83/?mibextid=wwXIfr')
        markup1.row(btn6, btn7)
        bot.send_message(callback.message.chat.id,"Let's be social ❤️",reply_markup=markup1)
#edubel
    elif callback.data == 'edubel':
        markupa2 = types.InlineKeyboardMarkup()
        btna4 = types.InlineKeyboardButton('نبذة عن جمهورية بيلاروسيا', callback_data='historybela')
        markupa2.row(btna4)
        btna5 = types.InlineKeyboardButton('تخصصات البكالوريوس', callback_data='bacalora')
        markupa2.row(btna5)
        btna6 = types.InlineKeyboardButton('تخصصات الماجستير و الدكتوراه', callback_data='magestra')
        markupa2.row(btna6)
       # btn8 = types.InlineKeyboardButton('الطب', callback_data= 'Medicine')
        # btn9 = types.InlineKeyboardButton('الهندسات', callback_data='Inginer')
        #markup2.row(btn8, btn9)
        bot.send_message(callback.message.chat.id, 'الدراسة في جمهورية بيلاروسيا 🇧🇾', reply_markup=markupa2)
    #en
    elif callback.data == 'edubel en':
        markupe2 = types.InlineKeyboardMarkup()
        btne4 = types.InlineKeyboardButton('About Belarus', callback_data='historybele')
        markupe2.row(btne4)
        btne5 = types.InlineKeyboardButton('Available Specialties', callback_data='bacalore')
        markupe2.row(btne5)
        btne6 = types.InlineKeyboardButton("Master's and Doctoral (PhD) Programs / Specialties", callback_data='magestre')
        markupe2.row(btne6)
        bot.send_message(callback.message.chat.id, 'Studying in the Republic of Belarus 🇧🇾', reply_markup=markupe2)
    #ru
    elif callback.data == 'edubel ru':
        markupr2 = types.InlineKeyboardMarkup()
        btnr4 = types.InlineKeyboardButton('О Республике Беларусь', callback_data='historybelr')
        markupr2.row(btnr4)
        btnr5 = types.InlineKeyboardButton('Доступные специальности', callback_data='bacalorr')
        markupr2.row(btnr5)
        btnr6 = types.InlineKeyboardButton("Специальности магистратуры и аспирантуры / докторантуры", callback_data='magestrr')
        markupr2.row(btnr6)
        bot.send_message(callback.message.chat.id, 'Обучение в Республике Беларусь 🇧🇾', reply_markup=markupr2)
    #fr
    elif callback.data == 'edubel fr':
        markupf2 = types.InlineKeyboardMarkup()
        btnf4 = types.InlineKeyboardButton('Présentation de la République de Biélorussie', callback_data='historybelf')
        markupf2.row(btnf4)
        btnf5 = types.InlineKeyboardButton('Spécialités disponibles', callback_data='bacalorf')
        markupf2.row(btnf5)
        btnf6 = types.InlineKeyboardButton("Spécialités de master et de doctorat", callback_data='magestrf')
        markupf2.row(btnf6)
        bot.send_message(callback.message.chat.id, 'Étudier en République de Biélorussie 🇧🇾', reply_markup=markupf2)
#aboutBelarus
    elif callback.data == 'historybela':
            markupa3 = types.InlineKeyboardMarkup()
            texta1 = ("اكتشف بيلاروسيا: بوابتك للتعليم العالمي والفرص الواعدة. \n"
                     "\n"
                     "مرحباً بك في قلب أوروبا! جمهورية بيلاروسيا ليست مجرد وجهة دراسية، إنها تجربة حياة متكاملة تمزج بين العراقة الأكاديمية والحداثة الآمنة. تخيل أن تدرس في جامعات يعود تاريخها لعقود، تحمل إرثاً علمياً عريقاً في تخصصات مثل الطب، والهندسة، وتكنولوجيا المعلومات، بتكاليف معقولة وجودة تعليمية تنافس العالمية. \n"
                     "\n"
                     " لماذا شركتنا هي خيارك الأمثل؟ \n"
                     "\n"
                     " نحن لا نقدم لك قبولاً جامعياً فحسب، بل نبني لك مستقبلاً. مع شركتنا، أنت لست مجرد طالب، أنت فرد من عائلتنا. نضمن لك: \n"
                     "\n"
                     " - قبولاً مضموناً في أفضل الجامعات الحكومية والخاصة. \n"
                     "\n"
                      " - دعماً شاملاً يمتد من لحظة تقديمك وحتى تخرجك، بما في ذلك الاستقبال من المطار، والسكن المريح، والتأمين الصحي. \n"
                     "\n"
                     " - إجراءات مبسطة وسريعة للتأشيرة، حيث نكون حلقة الوصل بينك وبين السفارة. \n"
                     "\n"
                     " - بيئة آمنة ومستقرة، فبيلاروسيا بلد يتمتع بمعدلات أمان عالية وطبيعة خلابة وتكلفة معيشة مناسبة جداً للطلاب. \n"
                     "\n"
                     ' انضم إلى آلاف الطلاب الذين اختاروا بيلاروسيا نقطة انطلاق لنجاحهم المهني. معنا، أنت لا تختار جامعة، بل تختار مستقبلاً واعداً في بلد يحترم العلم ويقدر الطموح.')
            bot.send_message(callback.message.chat.id, texta1, reply_markup=markupa3)
    #en
    elif callback.data == 'historybele':
            markupe3 = types.InlineKeyboardMarkup()
            texte1 = ("Discover Belarus: Your Gateway to World-Class Education and Promising Opportunities \n"
                     "\n"
                     "Welcome to the heart of Europe! The Republic of Belarus is more than just a study destination; it's a complete life experience that blends rich academic heritage with modern-day security. Imagine studying at universities with decades of history, carrying a profound scientific legacy in fields like Medicine, Engineering, and IT, all at an affordable cost and with a quality of education that competes on a global scale. \n"
                     "\n"
                     " Why is our company your perfect choice? \n"
                     "\n"
                     " We don’t just offer you university admission; we build your future. With us, you are not just a student, you are a member of our family. We guarantee: \n"
                     "\n"
                     " - Guaranteed admission to the best public and private universities. \n"
                     "\n"
                      " - Comprehensive support from the moment you apply until your graduation, including airport pickup, comfortable accommodation, and health insurance. \n"
                     "\n"
                     " - Simple and fast visa procedures, as we act as the bridge between you and the embassy. \n"
                     "\n"
                     " - A safe and stable environment. Belarus is a country with high safety standards, stunning nature, and a very affordable cost of living for students. \n"
                     "\n"
                     ' Join the thousands of students who have chosen Belarus as the launching pad for their professional success. With us, you are not just choosing a university; you are choosing a promising future in a country that respects science and values ambition.')
            bot.send_message(callback.message.chat.id, texte1, reply_markup=markupe3)
    #ru
    elif callback.data == 'historybelr':
        markupr3 = types.InlineKeyboardMarkup()
        textr1 = ("Добро пожаловать в сердце Европы! Республика Беларусь — это не просто место учёбы, это полноценный жизненный опыт, сочетающий академические традиции и современную безопасность. Представьте себе обучение в университетах с десятилетиями истории, которые несут в себе богатейшее научное наследие в области медицины, инженерии и IT-технологий — и всё это по доступной стоимости с качеством, конкурирующим на мировом уровне. \n"
                 "\n"
                 "Почему наша компания — ваш идеальный выбор? \n"
                 "\n"
                 " Мы не просто оформляем поступление в вуз — мы строим ваше будущее. С нами вы не просто студент, вы — часть нашей семьи. Мы гарантируем: \n"
                 "\n"
                 " - Гарантированное зачисление в лучшие государственные и частные университеты. \n"
                 "\n"
                 " - Комплексную поддержку на всех этапах: от подачи заявки до получения диплома, включая встречу в аэропорту, комфортное жильё и медицинскую страховку. \n"
                 "\n"
                 " - Простые и быстрые визовые процедуры — мы становимся вашим связующим звеном с посольством. \n"
                 "\n"
                 " - Безопасную и стабильную среду. Беларусь — страна с высоким уровнем безопасности, живописной природой и очень доступной стоимостью жизни для студентов. \n"
                 "\n"
                 ' Присоединяйтесь к тысячам студентов, которые выбрали Беларусь как трамплин для своего профессионального успеха. С нами вы выбираете не просто университет, а надёжное будущее в стране, где уважают науку и ценят амбиции.')
        bot.send_message(callback.message.chat.id, textr1, reply_markup=markupr3)
    #fr
    elif callback.data == 'historybelf':
        markupf3 = types.InlineKeyboardMarkup()
        textf1 = ("Découvrez la Biélorussie : Votre porte d'entrée vers une éducation mondiale et des opportunités prometteuses \n"
                 "\n"
                 "Bienvenue au cœur de l'Europe ! La République de Biélorussie n'est pas qu'une simple destination d'études, c'est une expérience de vie complète alliant un riche patrimoine académique à une sécurité moderne. Imaginez étudier dans des universités chargées d'histoire, porteuses d'un héritage scientifique profond dans des domaines comme la Médecine, l'Ingénierie et les Technologies de l'Information, le tout à un coût abordable et avec une qualité d'enseignement de niveau mondial. \n"
                 "\n"
                 " Pourquoi notre entreprise est-elle le choix idéal pour vous ? \n"
                 "\n"
                 " Nous ne nous contentons pas de vous offrir une admission à l'université ; nous construisons votre avenir. Avec nous, vous n'êtes pas qu'un simple étudiant, vous faites partie de notre famille. Nous vous garantissons : \n"
                 "\n"
                 " - Une admission assurée dans les meilleures universités publiques et privées. \n"
                 "\n"
                 " - Un soutien complet depuis votre candidature jusqu'à l'obtention de votre diplôme, y compris l'accueil à l'aéroport, un logement confortable et une assurance maladie. \n"
                 "\n"
                 " - Des procédures de visa simples et rapides, car nous sommes le lien direct entre vous et l'ambassade. \n"
                 "\n"
                 " - Un environnement sûr et stable. La Biélorussie est un pays jouissant d'un haut niveau de sécurité, d'une nature magnifique et d'un coût de la vie très abordable pour les étudiants. \n"
                 "\n"
                 " Rejoignez les milliers d'étudiants qui ont choisi la Biélorussie comme tremplin vers leur réussite professionnelle. Avec nous, vous ne choisissez pas seulement une université, vous choisissez un avenir prometteur dans un pays qui respecte la science et valorise l'ambition.")
        bot.send_message(callback.message.chat.id, textf1, reply_markup=markupf3)
#bacalor
    #ar
    elif callback.data == 'bacalora':
        markupa3 = types.InlineKeyboardMarkup()
        btna10 = types.InlineKeyboardButton('الهندسات', callback_data='Engineera')
        btna11 = types.InlineKeyboardButton('الطب', callback_data='Medicinea')
        markupa3.row(btna10,btna11)
        btna12 = types.InlineKeyboardButton('طب البيطري', callback_data='Veterinarya')
        btna13 = types.InlineKeyboardButton('تربية الرياضية', callback_data='Sporta')
        markupa3.row(btna12,btna13)
        btna14 = types.InlineKeyboardButton("ادارة أعمال و اقتصاد", callback_data='Economa')
        markupa3.row(btna14)
        bot.send_message(callback.message.chat.id, 'تخصصات البكالوريوس', reply_markup=markupa3)
    #en
    elif callback.data == 'bacalore':
        markupe3 = types.InlineKeyboardMarkup()
        btne10 = types.InlineKeyboardButton('Engineerings', callback_data='Engineere')
        btne11 = types.InlineKeyboardButton('Medicine', callback_data='Medicinee')
        markupe3.row(btne10, btne11)
        btne12 = types.InlineKeyboardButton('Veterinary Medicine', callback_data='Veterinarye')
        btne13 = types.InlineKeyboardButton('Sports Education', callback_data='Sporte')
        markupe3.row(btne12, btne13)
        btne14 = types.InlineKeyboardButton("Management and Economics", callback_data='Econome')
        markupe3.row(btne14)
        bot.send_message(callback.message.chat.id, 'Available Specialties', reply_markup=markupe3)
    #ru
    elif callback.data == 'bacalorr':
        markupr3 = types.InlineKeyboardMarkup()
        btnr10 = types.InlineKeyboardButton('Инженерия', callback_data='Engineerr')
        btnr11 = types.InlineKeyboardButton('Медицина', callback_data='Mediciner')
        markupr3.row(btnr10, btnr11)
        btnr12 = types.InlineKeyboardButton('Ветеринарная медицина', callback_data='Veterinaryr')
        btnr13 = types.InlineKeyboardButton('Спортивное образование', callback_data='Sportr')
        markupr3.row(btnr12, btnr13)
        btnr14 = types.InlineKeyboardButton("Менеджмент и экономика", callback_data='Economr')
        markupr3.row(btnr14)
        bot.send_message(callback.message.chat.id, 'Доступные специальности', reply_markup=markupr3)
    #fr
    elif callback.data == 'bacalorf':
        markupf3 = types.InlineKeyboardMarkup()
        btnf10 = types.InlineKeyboardButton('Ingénieries', callback_data='Engineerf')
        btnf11 = types.InlineKeyboardButton('Médecine', callback_data='Medicinef')
        markupf3.row(btnf10, btnf11)
        btnf12 = types.InlineKeyboardButton('la médecine vétérinaire', callback_data='Veterinaryf')
        btnf13 = types.InlineKeyboardButton('Éducation sportive', callback_data='Sportf')
        markupf3.row(btnf12, btnf13)
        btnf14 = types.InlineKeyboardButton("Gestion d'entreprise et économie", callback_data='Economf')
        markupf3.row(btnf14)
        bot.send_message(callback.message.chat.id, 'Spécialités disponibles', reply_markup=markupf3)
#Medicine
    #ar
    elif callback.data == 'Medicinea':
        markupa4 = types.InlineKeyboardMarkup()
        btna15 = types.InlineKeyboardButton('الجامعة الحكومية البيلاروسية للطب (العاصمة مينسك)', callback_data='bsmua')
        markupa4.row(btna15)
        #btna16 = types.InlineKeyboardButton('الجامعة الحكومية الطبية في مدينة غومل', callback_data='gsmua')
        #markupa4.row(btna16)
        #btna17 = types.InlineKeyboardButton('الجامعة الحكومية للطب في مدينة غرودنا', callback_data='grsmua')
        #markupa4.row(btna17)
        bot.send_message(callback.message.chat.id, 'الطب', reply_markup=markupa4)
    #en
    elif callback.data == 'Medicinee':
        markupe4 = types.InlineKeyboardMarkup()
        btne15 = types.InlineKeyboardButton('Belarusian State Medical University (capital Minsk)', callback_data='bsmue')
        markupe4.row(btne15)
        #btne16 = types.InlineKeyboardButton('الجامعة الحكومية الطبية في مدينة غومل', callback_data='gsmue')
        #markupe4.row(btne16)
        #btne17 = types.InlineKeyboardButton('الجامعة الحكومية للطب في مدينة غرودنا', callback_data='grsmue')
        #markupe4.row(btne17)
        bot.send_message(callback.message.chat.id, 'Medicine', reply_markup=markupe4)
    #ru
    elif callback.data == 'Mediciner':
        markupr4 = types.InlineKeyboardMarkup()
        btnr15 = types.InlineKeyboardButton('Белорусский государственный медицинский университет (столица Минск)',callback_data='bsmur')
        markupr4.row(btnr15)
        # btne16 = types.InlineKeyboardButton('الجامعة الحكومية الطبية في مدينة غومل', callback_data='gsmue')
        # markupe4.row(btne16)
        # btne17 = types.InlineKeyboardButton('الجامعة الحكومية للطب في مدينة غرودنا', callback_data='grsmue')
        # markupe4.row(btne17)
        bot.send_message(callback.message.chat.id, 'Медицина', reply_markup=markupr4)
    #fr
    elif callback.data == 'Medicinef':
        markupf4 = types.InlineKeyboardMarkup()
        btnf15 = types.InlineKeyboardButton("Université médicale d'État biélorusse (capitale Minsk)",callback_data='bsmuf')
        markupf4.row(btnf15)
        # btne16 = types.InlineKeyboardButton('الجامعة الحكومية الطبية في مدينة غومل', callback_data='gsmue')
        # markupe4.row(btne16)
        # btne17 = types.InlineKeyboardButton('الجامعة الحكومية للطب في مدينة غرودنا', callback_data='grsmue')
        # markupe4.row(btne17)
        bot.send_message(callback.message.chat.id, 'Медицина', reply_markup=markupf4)
#bsmu
    #ar
    elif callback.data == 'bsmua':
        markupa5 = types.InlineKeyboardMarkup()
        btna18 = types.InlineKeyboardButton('نبذة عن الجامعة', callback_data='historybsmua')
        btna19 = types.InlineKeyboardButton('الكليات', callback_data='fakulteta')
        markupa5.row(btna18, btna19)
        bot.send_message(callback.message.chat.id,'الجامعة الحكومية البيلاروسية للطب (العاصمة مينسك)', reply_markup=markupa5)
    elif callback.data == 'historybsmua':
            markupa6 = types.InlineKeyboardMarkup()
            texta1 = (
                'جامعة بيلاروسيا الحكومية الطبية هي المؤسسة الطبية التعليمية الرائدة في جمهورية بيلاروسيا، وتتمتع بسلطة وتقدير مستحقين ليس فقط داخل بيلاروسيا، بل وأيضاً خارج حدودها. في نوفمبر من عام 2021، احتفلت الجامعة بمرور 100 عام على تأسيسها.\n'
                '\n'
                'يعود تاريخ بدايتها إلى عام 1921، عندما أُعلن عن افتتاح جامعة بيلاروسيا الحكومية، والتي كانت تضم كلية الطب ضمن تكوينها. وفي عام 1930، انفصلت كلية الطب لتصبح مؤسسة تعليمية مستقلة. أقيم أول تخرّج للأطباء في عام 1925، حيث حصل 21 شخصاً على دبلوم إتمام الكلية.\n'
                '\n'
                'في عام 2001، تم تغيير اسم معهد مينسك الطبي الحكومي (كما كان يُعرف في ذلك الوقت) إلى جامعة بيلاروسيا الحكومية للطب، وحصلت على لقب الجامعة الطبية الرائدة في جمهورية بيلاروسيا.\n'
                '\n'
                ' تضم آلاف الطلاب الأجانب من مئات الجنسيات المختلفة.')
            bot.send_message(callback.message.chat.id, texta1, reply_markup=markupa6)
    elif callback.data == 'fakulteta':
        markupa7 = types.InlineKeyboardMarkup()
        btna20 = types.InlineKeyboardButton('كليّة الطلّاب الأجانب', callback_data='InternationalStuda')
        #btna21 = types.InlineKeyboardButton('كلية طب الأسنان', callback_data='dentfak')
        #btna22 = types.InlineKeyboardButton('كلية الصيدلة', callback_data='pharmfak')
        markupa7.row(btna20)
        bot.send_message(callback.message.chat.id, 'الكليات', reply_markup=markupa7)

    elif callback.data == 'InternationalStuda':
        # Создаём клавиатуру с кнопкой (пример)
        markupa8 = types.InlineKeyboardMarkup()
       # button = types.InlineKeyboardButton("Назад", callback_data='back')
        #markup7.add(button)

        # Путь к фото (относительно папки запуска скрипта)
        photo_path = "image/BSMUa.png"
        try:
            with open(photo_path, 'rb') as f:
                bot.send_photo(
                    chat_id=callback.message.chat.id,
                    photo=f,
                    reply_markup=markupa8
                )
        except FileNotFoundError:
            bot.send_message(
                chat_id=callback.message.chat.id,
                text="Error!"
            )
    #elif callback.data == 'medfak':
     #   markup7 = types.InlineKeyboardMarkup()
      #  bot.send_photo(callback.message.chat.id, photo="image/GSTU1.jpg", reply_markup=markup7)
            #PhotoImage = ""
       # bot.send_photo(callback.message.chat.id, photo="https://drive.google.com/file/d/1dQ7vnjSqZPkDLOgF9I1McyOMUG0lMGcX/view?usp=sharing", reply_markup=markup7)
            #data = 'url = 'https://drive.google.com/drive/u/0/folders/18pULF7miWxJaDM2-zuWaotS4ZEgy1_7P''
          #  data = [
           #        ["#" , "التخصـص", "التكلفة السنوية", "العملة"],
            #       ["1" , "الطب العام", "5400", "دولار أمريكي"],
             #      ["2" , "طب الأسـنان", "6000", "دولار أمريكي"],
              #     ["3" , "الصيدلة", "5000", "دولار أمريكي"]
               #    ]

            #table = tabulate(data, headers="firstrow", tablefmt="grid")

    # bot.send_message(callback.message.chat.id,f"```\n{table}\n```", parse_mode="MarkdownV2", reply_markup=markup7)

   #en
    elif callback.data == 'bsmue':
        markupe5 = types.InlineKeyboardMarkup()
        btne18 = types.InlineKeyboardButton('About the University', callback_data='historybsmue')
        btne19 = types.InlineKeyboardButton('Faculties', callback_data='fakultete')
        markupe5.row(btne18, btne19)
        bot.send_message(callback.message.chat.id, 'Belarusian State Medical University (capital Minsk)',reply_markup=markupe5)
    elif callback.data == 'historybsmue':
        markupe6 = types.InlineKeyboardMarkup()
        texte1 = (
            'Belarusian State Medical University is the leading medical educational institution of the Republic of Belarus and enjoys well-deserved authority and recognition not only within Belarus, but also far beyond its borders. In November 2021, the University celebrated the 100th anniversary of its founding.\n'
            '\n'
            'Its history dates back to 1921, when the opening of the Belarusian State University was announced, which included a Faculty of Medicine within its structure. In 1930, the Faculty of Medicine was separated into an independent educational institution. The first graduation of doctors took place in 1925, with 21 people receiving diplomas upon completion of the faculty.\n'
            '\n'
            'In 2001, the Minsk State Medical Institute (as it was known at the time) was renamed the Belarusian State Medical University and received the status of the leading medical university of the Republic of Belarus.\n'
            '\n'
            ' The University is home to thousands of international students from hundreds of different nationalities.')
        bot.send_message(callback.message.chat.id, texte1, reply_markup=markupe6)
    elif callback.data == 'fakultete':
        markupe7 = types.InlineKeyboardMarkup()
        btne20 = types.InlineKeyboardButton('Faculty of International Students', callback_data='InternationalStude')
        # btna21 = types.InlineKeyboardButton('كلية طب الأسنان', callback_data='dentfak')
        # btna22 = types.InlineKeyboardButton('كلية الصيدلة', callback_data='pharmfak')
        markupe7.row(btne20)
        bot.send_message(callback.message.chat.id, 'Faculties', reply_markup=markupe7)

    elif callback.data == 'InternationalStude':
        # Создаём клавиатуру с кнопкой (пример)
        markupe8 = types.InlineKeyboardMarkup()
        # button = types.InlineKeyboardButton("Назад", callback_data='back')
        # markup7.add(button)

        # Путь к фото (относительно папки запуска скрипта)
        photo_path = "image/BSMUa.png"
        try:
            with open(photo_path, 'rb') as f:
                bot.send_photo(
                    chat_id=callback.message.chat.id,
                    photo=f,
                    reply_markup=markupe8
                )
        except FileNotFoundError:
            bot.send_message(
                chat_id=callback.message.chat.id,
                text="Error!"
            )
    #ru
    elif callback.data == 'bsmur':
        markupr5 = types.InlineKeyboardMarkup()
        btnr18 = types.InlineKeyboardButton('Об университете', callback_data='historybsmur')
        btnr19 = types.InlineKeyboardButton('Факультеты', callback_data='fakultetr')
        markupr5.row(btnr18, btnr19)
        bot.send_message(callback.message.chat.id, 'Белорусский государственный медицинский университет (столица Минск)',reply_markup=markupr5)
    elif callback.data == 'historybsmur':
        markupr6 = types.InlineKeyboardMarkup()
        textr1 = ('Белорусский государственный медицинский университет является ведущим медицинским образовательным учреждением Республики Беларусь и пользуется заслуженным авторитетом и признанием не только внутри Беларуси, но и далеко за её пределами. В ноябре 2021 года университет отметил 100-летие со дня своего основания.\n'
            '\n'
            'История университета начинается в 1921 году, когда было объявлено об открытии Белорусского государственного университета, в состав которого входил медицинский факультет. В 1930 году медицинский факультет был выделен в самостоятельное образовательное учреждение. Первый выпуск врачей состоялся в 1925 году — 21 человек получил диплом об окончании факультета.\n'
            '\n'
            'В 2001 году Минский государственный медицинский институт (как он тогда назывался) был переименован в Белорусский государственный медицинский университет и получил статус ведущего медицинского университета Республики Беларусь.\n'
            '\n'
            ' В университете обучаются тысячи иностранных студентов из сотен различных стран.')
        bot.send_message(callback.message.chat.id, textr1, reply_markup=markupr6)
    elif callback.data == 'fakultetr':
        markupr7 = types.InlineKeyboardMarkup()
        btnr20 = types.InlineKeyboardButton('Факультет иностранных учащихся', callback_data='InternationalStudr')
        # btna21 = types.InlineKeyboardButton('كلية طب الأسنان', callback_data='dentfak')
        # btna22 = types.InlineKeyboardButton('كلية الصيدلة', callback_data='pharmfak')
        markupr7.row(btnr20)
        bot.send_message(callback.message.chat.id, 'Факультеты', reply_markup=markupr7)

    elif callback.data == 'InternationalStudr':
        # Создаём клавиатуру с кнопкой (пример)
        markupr8 = types.InlineKeyboardMarkup()
        # button = types.InlineKeyboardButton("Назад", callback_data='back')
        # markup7.add(button)

        # Путь к фото (относительно папки запуска скрипта)
        photo_path = "image/BSMUa.png"
        try:
            with open(photo_path, 'rb') as f:
                bot.send_photo(
                    chat_id=callback.message.chat.id,
                    photo=f,
                    reply_markup=markupr8
                )
        except FileNotFoundError:
            bot.send_message(
                chat_id=callback.message.chat.id,
                text="Error!"
            )
    #fr
    elif callback.data == 'bsmuf':
        markupf5 = types.InlineKeyboardMarkup()
        btnf18 = types.InlineKeyboardButton("À propos de l'université", callback_data='historybsmuf')
        btnf19 = types.InlineKeyboardButton('Facultés', callback_data='fakultetf')
        markupf5.row(btnf18, btnf19)
        bot.send_message(callback.message.chat.id,"Université médicale d'État biélorusse (capitale Minsk)", reply_markup=markupf5)
    elif callback.data == 'historybsmuf':
        markupf6 = types.InlineKeyboardMarkup()
        textf1 = (
            "L'Université médicale d'État de Biélorussie est l'établissement d'enseignement médical leader de la République de Biélorussie et jouit d'une autorité et d'une reconnaissance méritées non seulement en Biélorussie, mais aussi bien au-delà de ses frontières. En novembre 2021, l'Université a célébré le 100e anniversaire de sa fondation.\n"
            "\n"
            "Son histoire remonte à 1921, lorsque l'ouverture de l'Université d'État de Biélorussie fut annoncée, laquelle comprenait une faculté de médecine dans sa composition. En 1930, la faculté de médecine fut séparée pour devenir un établissement d'enseignement indépendant. La première promotion de médecins eut lieu en 1925, avec 21 personnes ayant reçu un diplôme de fin d'études de la faculté.\n"
            "\n"
            "En 2001, l'Institut médical d'État de Minsk (comme on l'appelait alors) fut renommé Université médicale d'État de Biélorussie et reçut le statut d'université médicale leader de la République de Biélorussie.\n"
            "\n"
            " L'Université accueille des milliers d'étudiants étrangers provenant de centaines de nationalités différentes.")
        bot.send_message(callback.message.chat.id, textf1, reply_markup=markupf6)
    elif callback.data == 'fakultetf':
        markupf7 = types.InlineKeyboardMarkup()
        btnf20 = types.InlineKeyboardButton('Faculté des étudiants étrangers', callback_data='InternationalStudf')
        # btna21 = types.InlineKeyboardButton('كلية طب الأسنان', callback_data='dentfak')
        # btna22 = types.InlineKeyboardButton('كلية الصيدلة', callback_data='pharmfak')
        markupf7.row(btnf20)
        bot.send_message(callback.message.chat.id, 'Facultés', reply_markup=markupf7)

    elif callback.data == 'InternationalStudf':
        # Создаём клавиатуру с кнопкой (пример)
        markupf8 = types.InlineKeyboardMarkup()
        # button = types.InlineKeyboardButton("Назад", callback_data='back')
        # markup7.add(button)

        # Путь к фото (относительно папки запуска скрипта)
        photo_path = "image/BSMUa.png"
        try:
            with open(photo_path, 'rb') as f:
                bot.send_photo(
                    chat_id=callback.message.chat.id,
                    photo=f,
                    reply_markup=markupf8
                )
        except FileNotFoundError:
            bot.send_message(
                chat_id=callback.message.chat.id,
                text="Error!"
            )

#Veterinary Medicine
    #ar
    elif callback.data == 'Veterinarya':
        markupa9 = types.InlineKeyboardMarkup()
        btna23 = types.InlineKeyboardButton('أكاديمية فيتبسك الحكومية للطب البيطري', callback_data='vsavma')
        markupa9.row(btna23)
        bot.send_message(callback.message.chat.id, 'طب البيطري', reply_markup=markupa9)
    # en
    elif callback.data == 'Veterinarye':
        markupe9 = types.InlineKeyboardMarkup()
        btne23 = types.InlineKeyboardButton('Vitebsk State Academy of Veterinary Medicine', callback_data='vsavme')
        markupe9.row(btne23)
        bot.send_message(callback.message.chat.id, 'Veterinary Medicine', reply_markup=markupe9)
    # ru
    elif callback.data == 'Veterinaryr':
        markupr9 = types.InlineKeyboardMarkup()
        btnr23 = types.InlineKeyboardButton('Витебская государственная академия ветеринарной медицины', callback_data='vsavmr')
        markupr9.row(btnr23)
        bot.send_message(callback.message.chat.id, 'Ветеринарная медицина', reply_markup=markupr9)
    # fr
    elif callback.data == 'Veterinaryf':
        markupf9 = types.InlineKeyboardMarkup()
        btnf23 = types.InlineKeyboardButton("Académie d'État de médecine vétérinaire de Vitebsk", callback_data='vsavmf')
        markupf9.row(btnf23)
        bot.send_message(callback.message.chat.id, 'la médecine vétérinaire', reply_markup=markupf9)
#vsavm
    #ar
    elif callback.data == 'vsavma':
        markupa10 = types.InlineKeyboardMarkup()
        btna24 = types.InlineKeyboardButton('نبذة عن الأكاديمة', callback_data='historyvsavma')
        btna25 = types.InlineKeyboardButton('الكليات', callback_data='fakulteta1')
        markupa10.row(btna24, btna25)
        bot.send_message(callback.message.chat.id,'أكاديمية فيتبسك الحكومية للطب البيطري', reply_markup=markupa10)
    elif callback.data == 'historyvsavma':
            markupa11 = types.InlineKeyboardMarkup()
            texta2 = (
                'أكاديمية فيتبسك للطب البيطري: ارعَ الحياة، وابنِ مستقبلاً عالمياً\n'
                '\n'
                ' هل يدفعك شغف رعاية الحيوان نحو مهنة نبيلة ومربحة؟ أكاديمية فيتبسك الحكومية للطب البيطري (VSAVM) هي إحدى أعرق المؤسسات في أوروبا الشرقية وأكثرها احتراماً. هنا، تجتمع الخبرة الأكاديمية الممتدة لعقود مع المختبرات الحديثة والعيادات التدريبية الواقعية. تقدم الأكاديمية تخصصات فريدة تشمل الطب البيطري، الخبرة البيطرية والصيدلة البيطرية. ادرس في مدينة فيتبسك الجميلة والآمنة، وتخرج وأنت طبيب بيطري معتمد في مختلف دول العالم. مع شركتنا، نضمن لك قبولك ودعمك الكامل لتحقيق حلمك في مدينة الثقافة والفنون.')
            bot.send_message(callback.message.chat.id, texta2, reply_markup=markupa11)
    elif callback.data == 'fakulteta1':
        markupa12 = types.InlineKeyboardMarkup()
        btna26 = types.InlineKeyboardButton('كلية التكنولوجيا الحيوية', callback_data='FacultyofBiotechnologya')
        markupa12.row(btna26)
        btna27 = types.InlineKeyboardButton('كلية الطب البيطري', callback_data='FacultyofVeterinaryMedicinea')
        #btna22 = types.InlineKeyboardButton('كلية الصيدلة', callback_data='pharmfak')
        markupa12.row(btna27)
        bot.send_message(callback.message.chat.id, 'الكليات', reply_markup=markupa12)

    elif callback.data == 'FacultyofBiotechnologya':
        # Создаём клавиатуру с кнопкой (пример)
        markupa13 = types.InlineKeyboardMarkup()
       # button = types.InlineKeyboardButton("Назад", callback_data='back')
        #markup7.add(button)

        # Путь к фото (относительно папки запуска скрипта)
        photo_path = ""
        try:
            with open(photo_path, 'rb') as f:
                bot.send_photo(
                    chat_id=callback.message.chat.id,
                    photo=f,
                    reply_markup=markupa13
                )
        except FileNotFoundError:
            bot.send_message(
                chat_id=callback.message.chat.id,
                text="Error!"
            )
    elif callback.data == 'FacultyofVeterinaryMedicinea':
        # Создаём клавиатуру с кнопкой (пример)
        markupa14 = types.InlineKeyboardMarkup()
       # button = types.InlineKeyboardButton("Назад", callback_data='back')
        #markup7.add(button)

        # Путь к фото (относительно папки запуска скрипта)
        photo_path = ""
        try:
            with open(photo_path, 'rb') as f:
                bot.send_photo(
                    chat_id=callback.message.chat.id,
                    photo=f,
                    reply_markup=markupa14
                )
        except FileNotFoundError:
            bot.send_message(
                chat_id=callback.message.chat.id,
                text="Error!"
            )
    # en
    elif callback.data == 'vsavme':
        markupe10 = types.InlineKeyboardMarkup()
        btne24 = types.InlineKeyboardButton('About the Academy', callback_data='historyvsavme')
        btne25 = types.InlineKeyboardButton('Faculties', callback_data='fakultete1')
        markupe10.row(btne24, btne25)
        bot.send_message(callback.message.chat.id, 'Vitebsk State Academy of Veterinary Medicine', reply_markup=markupe10)
    elif callback.data == 'historyvsavme':
        markupe11 = types.InlineKeyboardMarkup()
        texte2 = (
            'Vitebsk Academy of Veterinary Medicine: Nurture Life, Build a Global Future\n'
            '\n'
            'Does your passion for animal care drive you towards a noble and profitable profession? The Vitebsk State Academy of Veterinary Medicine (VGAVM) is one of the oldest and most respected institutions in Eastern Europe. Here, decades of academic expertise blend with modern laboratories and real-life training clinics. The academy offers unique specializations including Veterinary Medicine, Veterinary Expertise, and Veterinary Pharmacy. Study in the beautiful and safe city of Vitebsk, and graduate as a veterinarian accredited in various countries worldwide. With our company, we guarantee your admission and full support to achieve your dream in the city of culture and arts.')
        bot.send_message(callback.message.chat.id, texte2, reply_markup=markupe11)
    elif callback.data == 'fakultete1':
        markupe12 = types.InlineKeyboardMarkup()
        btne26 = types.InlineKeyboardButton('Faculty of Biotechnology', callback_data='FacultyofBiotechnologye')
        markupe12.row(btne26)
        btne27 = types.InlineKeyboardButton('Faculty of Veterinary Medicine', callback_data='FacultyofVeterinaryMedicinee')
        # btna22 = types.InlineKeyboardButton('كلية الصيدلة', callback_data='pharmfak')
        markupe12.row(btne27)
        bot.send_message(callback.message.chat.id, 'Faculties', reply_markup=markupe12)

    elif callback.data == 'FacultyofBiotechnologye':
        # Создаём клавиатуру с кнопкой (пример)
        markupe13 = types.InlineKeyboardMarkup()
        # button = types.InlineKeyboardButton("Назад", callback_data='back')
        # markup7.add(button)

        # Путь к фото (относительно папки запуска скрипта)
        photo_path = ""
        try:
            with open(photo_path, 'rb') as f:
                bot.send_photo(
                    chat_id=callback.message.chat.id,
                    photo=f,
                    reply_markup=markupe13
                )
        except FileNotFoundError:
            bot.send_message(
                chat_id=callback.message.chat.id,
                text="Error!"
            )
    elif callback.data == 'FacultyofVeterinaryMedicinee':
        # Создаём клавиатуру с кнопкой (пример)
        markupe14 = types.InlineKeyboardMarkup()
        # button = types.InlineKeyboardButton("Назад", callback_data='back')
        # markup7.add(button)

        # Путь к фото (относительно папки запуска скрипта)
        photo_path = ""
        try:
            with open(photo_path, 'rb') as f:
                bot.send_photo(
                    chat_id=callback.message.chat.id,
                    photo=f,
                    reply_markup=markupe14
                )
        except FileNotFoundError:
            bot.send_message(
                chat_id=callback.message.chat.id,
                text="Error!"
            )
     # ru
    elif callback.data == 'vsavmr':
        markupr10 = types.InlineKeyboardMarkup()
        btnr24 = types.InlineKeyboardButton('Об Академии', callback_data='historyvsavmr')
        btnr25 = types.InlineKeyboardButton('Факультеты', callback_data='fakultetr1')
        markupr10.row(btnr24, btnr25)
        bot.send_message(callback.message.chat.id, 'Витебская государственная академия ветеринарной медицины', reply_markup=markupr10)
    elif callback.data == 'historyvsavmr':
        markupr11 = types.InlineKeyboardMarkup()
        textr2 = (
            'Витебская академия ветеринарной медицины: Береги жизнь, строй глобальное будущее\n'
            '\n'
            'Ваша страсть к уходу за животными ведёт вас к благородной и прибыльной профессии? Витебская государственная академия ветеринарной медицины (ВГАВМ) — одно из старейших и наиболее уважаемых учебных заведений Восточной Европы. Здесь многолетний академический опыт сочетается с современными лабораториями и реальными учебными клиниками. Академия предлагает уникальные специальности: ветеринарная медицина, ветеринарно-санитарная экспертиза и ветеринарная фармация. Учитесь в прекрасном и безопасном Витебске и станьте ветеринарным врачом, признанным в разных странах мира. С нашей компанией мы гарантируем вам зачисление и полную поддержку для исполнения вашей мечты в городе культуры и искусства.')
        bot.send_message(callback.message.chat.id, textr2, reply_markup=markupr11)
    elif callback.data == 'fakultetr1':
        markupr12 = types.InlineKeyboardMarkup()
        btnr26 = types.InlineKeyboardButton('Биотехнологический факультет', callback_data='FacultyofBiotechnologyr')
        markupr12.row(btnr26)
        btnr27 = types.InlineKeyboardButton('Факультет ветеринарной медицины', callback_data='FacultyofVeterinaryMediciner')
        # btna22 = types.InlineKeyboardButton('كلية الصيدلة', callback_data='pharmfak')
        markupr12.row(btnr27)
        bot.send_message(callback.message.chat.id, 'Факультеты', reply_markup=markupr12)

    elif callback.data == 'FacultyofBiotechnologyr':
        # Создаём клавиатуру с кнопкой (пример)
        markupr13 = types.InlineKeyboardMarkup()
        # button = types.InlineKeyboardButton("Назад", callback_data='back')
        # markup7.add(button)

        # Путь к фото (относительно папки запуска скрипта)
        photo_path = ""
        try:
            with open(photo_path, 'rb') as f:
                bot.send_photo(
                    chat_id=callback.message.chat.id,
                    photo=f,
                    reply_markup=markupr13
                )
        except FileNotFoundError:
            bot.send_message(
                chat_id=callback.message.chat.id,
                text="Error!"
            )
    elif callback.data == 'FacultyofVeterinaryMediciner':
        # Создаём клавиатуру с кнопкой (пример)
        markupr14 = types.InlineKeyboardMarkup()
        # button = types.InlineKeyboardButton("Назад", callback_data='back')
        # markup7.add(button)

        # Путь к фото (относительно папки запуска скрипта)
        photo_path = ""
        try:
            with open(photo_path, 'rb') as f:
                bot.send_photo(
                    chat_id=callback.message.chat.id,
                    photo=f,
                    reply_markup=markupr14
                )
        except FileNotFoundError:
            bot.send_message(
                chat_id=callback.message.chat.id,
                text="Error!"
            )
     # fr
    elif callback.data == 'vsavmf':
        markupf10 = types.InlineKeyboardMarkup()
        btnf24 = types.InlineKeyboardButton('À propos de Académie', callback_data='historyvsavmf')
        btnf25 = types.InlineKeyboardButton('Facultés', callback_data='fakultetf1')
        markupf10.row(btnf24, btnf25)
        bot.send_message(callback.message.chat.id, 'Витебская государственная академия ветеринарной медицины', reply_markup=markupf10)
    elif callback.data == 'historyvsavmf':
        markupf11 = types.InlineKeyboardMarkup()
        textf2 = (
            'Académie vétérinaire de Vitebsk : Prenez soin de la vie, construisez un avenir mondial\n'
            '\n'
            "Votre passion pour le soin des animaux vous guide vers une profession noble et lucrative ? L'Académie d'État de Médecine Vétérinaire de Vitebsk (VGAVM) est l'une des institutions les plus anciennes et les plus respectées d'Europe de l'Est. Ici, des décennies d'expertise académique se mêlent à des laboratoires modernes et à des cliniques de formation en conditions réelles. L'académie propose des spécialisations uniques : Médecine Vétérinaire, Expertise Vétérinaire et Pharmacie Vétérinaire. Étudiez dans la belle et sûre ville de Vitebsk, et obtenez votre diplôme de vétérinaire reconnu dans de nombreux pays du monde. Avec notre entreprise, nous vous garantissons votre admission et un soutien complet pour réaliser votre rêve dans la ville de la culture et des arts.")
        bot.send_message(callback.message.chat.id, textf2, reply_markup=markupf11)
    elif callback.data == 'fakultetf1':
        markupf12 = types.InlineKeyboardMarkup()
        btnf26 = types.InlineKeyboardButton('Faculté de biotechnologie', callback_data='FacultyofBiotechnologyf')
        markupf12.row(btnf26)
        btnf27 = types.InlineKeyboardButton('Faculté de médecine vétérinaire', callback_data='FacultyofVeterinaryMedicinef')
        # btna22 = types.InlineKeyboardButton('كلية الصيدلة', callback_data='pharmfak')
        markupf12.row(btnf27)
        bot.send_message(callback.message.chat.id, 'Facultés', reply_markup=markupf12)

    elif callback.data == 'FacultyofBiotechnologyf':
        # Создаём клавиатуру с кнопкой (пример)
        markupf13 = types.InlineKeyboardMarkup()
        # button = types.InlineKeyboardButton("Назад", callback_data='back')
        # markup7.add(button)

        # Путь к фото (относительно папки запуска скрипта)
        photo_path = ""
        try:
            with open(photo_path, 'rb') as f:
                bot.send_photo(
                    chat_id=callback.message.chat.id,
                    photo=f,
                    reply_markup=markupf13
                )
        except FileNotFoundError:
            bot.send_message(
                chat_id=callback.message.chat.id,
                text="Error!"
            )
    elif callback.data == 'FacultyofVeterinaryMedicinef':
        # Создаём клавиатуру с кнопкой (пример)
        markupf14 = types.InlineKeyboardMarkup()
        # button = types.InlineKeyboardButton("Назад", callback_data='back')
        # markup7.add(button)

        # Путь к фото (относительно папки запуска скрипта)
        photo_path = ""
        try:
            with open(photo_path, 'rb') as f:
                bot.send_photo(
                    chat_id=callback.message.chat.id,
                    photo=f,
                    reply_markup=markupf14
                )
        except FileNotFoundError:
            bot.send_message(
                chat_id=callback.message.chat.id,
                text="Error!"
            )

#Sport
     #ar
    elif callback.data == 'Sporta':
        markupa15 = types.InlineKeyboardMarkup()
        btna28 = types.InlineKeyboardButton('الجامعة البيلاروسية الحكومية للثقافة البدنية في مينسك', callback_data='bsupca')
        markupa15.row(btna28)
        bot.send_message(callback.message.chat.id, 'تربية الرياضية', reply_markup=markupa15)
    #en
    elif callback.data == 'Sporte':
        markupe15 = types.InlineKeyboardMarkup()
        btne28 = types.InlineKeyboardButton('Belarusian State University of Physical Culture in Minsk', callback_data='bsupce')
        markupe15.row(btne28)
        bot.send_message(callback.message.chat.id, 'Sports Education', reply_markup=markupe15)
    #ru
    elif callback.data == 'Sportr':
        markupr15 = types.InlineKeyboardMarkup()
        btnr28 = types.InlineKeyboardButton('Белорусский государственный университет физической культуры', callback_data='bsupcr')
        markupr15.row(btnr28)
        bot.send_message(callback.message.chat.id, 'Спортивное образование', reply_markup=markupr15)
    # fr
    elif callback.data == 'Sportf':
        markupf15 = types.InlineKeyboardMarkup()
        btnf28 = types.InlineKeyboardButton("L'Université d'État de Culture Physique de Biélorussie à Minsk",callback_data='bsupcf')
        markupf15.row(btnf28)
        bot.send_message(callback.message.chat.id, 'Éducation sportive', reply_markup=markupf15)

#BSUPC
    #ar
    elif callback.data == 'bsupca':
        markupa16 = types.InlineKeyboardMarkup()
        btna29 = types.InlineKeyboardButton('نبذة عن الجامعة', callback_data='historybsupca')
        btna30 = types.InlineKeyboardButton('الكليات', callback_data='fakulteta2')
        markupa16.row(btna29, btna30)
        bot.send_message(callback.message.chat.id,'الجامعة البيلاروسية الحكومية للثقافة البدنية في مينسك', reply_markup=markupa16)
    elif callback.data == 'historybsupca':
            markupa17 = types.InlineKeyboardMarkup()
            texta3 = (
                'جامعة الرياضة في مينسك: ابقِ قوياً، وتخرّج بطلاً\n'
                '\n'
                'هل أنت شغوف بالرياضة وتريد تحويلها إلى مهنة عالمية؟ الجامعة البيلاروسية الحكومية للثقافة البدنية في مينسك هي المكان الذي صَنع الأبطال الأولمبيين. تقدم لك هذه الجامعة الفريدة برامج أكاديمية متخصصة في التدريب الرياضي، والإدارة الرياضية، والعلاج الطبيعي، وإعادة التأهيل. ادرس في منشآت أولمبية المستوى، على أيدي مدربين خبراء، واجمع بين شغفك وشهادتك الجامعية. مع شركتنا، انطلاقتك الاحترافية نحو الذهب تبدأ من هنا.')
            bot.send_message(callback.message.chat.id, texta3, reply_markup=markupa17)
    elif callback.data == 'fakulteta2':
        markupa18 = types.InlineKeyboardMarkup()
        btna31 = types.InlineKeyboardButton('كلية التربية الرياضية للألعاب الرياضية والفنون القتالية', callback_data='TeamSportsandMartialArtsa')
        markupa18.row(btna31)
        btna32 = types.InlineKeyboardButton('كلية التربية الرياضية للرياضات الجماهيرية', callback_data='MassSportsa')
        markupa18.row(btna32)
        btna33 = types.InlineKeyboardButton('كلية الثقافة البدنية الصحية', callback_data='PhysicalEducationa')
        markupa18.row(btna33)
        btna34 = types.InlineKeyboardButton('كلية إدارة الرياضة والسياحة والضيافة', callback_data='TourismandHospitalityManagementa')
        markupa18.row(btna34)
        bot.send_message(callback.message.chat.id, 'الكليات', reply_markup=markupa18)

    elif callback.data == 'TeamSportsandMartialArtsa':
        # Создаём клавиатуру с кнопкой (пример)
        markupa19 = types.InlineKeyboardMarkup()
       # button = types.InlineKeyboardButton("Назад", callback_data='back')
        #markup7.add(button)

        # Путь к фото (относительно папки запуска скрипта)
        photo_path = "image/BSUPCTeamSportsandMartialArtsa.png"
        try:
            with open(photo_path, 'rb') as f:
                bot.send_photo(
                    chat_id=callback.message.chat.id,
                    photo=f,
                    reply_markup=markupa19
                )
        except FileNotFoundError:
            bot.send_message(
                chat_id=callback.message.chat.id,
                text="Error!"
            )
    elif callback.data == 'MassSportsa':
        # Создаём клавиатуру с кнопкой (пример)
        markupa20 = types.InlineKeyboardMarkup()
       # button = types.InlineKeyboardButton("Назад", callback_data='back')
        #markup7.add(button)

        # Путь к фото (относительно папки запуска скрипта)
        photo_path = "image/BSUPCMassSportsa.png"
        try:
            with open(photo_path, 'rb') as f:
                bot.send_photo(
                    chat_id=callback.message.chat.id,
                    photo=f,
                    reply_markup=markupa20
                )
        except FileNotFoundError:
            bot.send_message(
                chat_id=callback.message.chat.id,
                text="Error!"
            )
    elif callback.data == 'PhysicalEducationa':
        # Создаём клавиатуру с кнопкой (пример)
        markupa21 = types.InlineKeyboardMarkup()
       # button = types.InlineKeyboardButton("Назад", callback_data='back')
        #markup7.add(button)

        # Путь к фото (относительно папки запуска скрипта)
        photo_path = "image/BSUPCPhysicalEducationa.png"
        try:
            with open(photo_path, 'rb') as f:
                bot.send_photo(
                    chat_id=callback.message.chat.id,
                    photo=f,
                    reply_markup=markupa21
                )
        except FileNotFoundError:
            bot.send_message(
                chat_id=callback.message.chat.id,
                text="Error!"
            )
    elif callback.data == 'TourismandHospitalityManagementa':
        # Создаём клавиатуру с кнопкой (пример)
        markupa22 = types.InlineKeyboardMarkup()
       # button = types.InlineKeyboardButton("Назад", callback_data='back')
        #markup7.add(button)

        # Путь к фото (относительно папки запуска скрипта)
        photo_path = "image/BSUPCTourismandHospitalityManagementa.png"
        try:
            with open(photo_path, 'rb') as f:
                bot.send_photo(
                    chat_id=callback.message.chat.id,
                    photo=f,
                    reply_markup=markupa22
                )
        except FileNotFoundError:
            bot.send_message(
                chat_id=callback.message.chat.id,
                text="Error!"
            )
    #en
    elif callback.data == 'bsupce':
        markupe16 = types.InlineKeyboardMarkup()
        btne29 = types.InlineKeyboardButton('About the University', callback_data='historybsupce')
        btne30 = types.InlineKeyboardButton('Faculties', callback_data='fakultete2')
        markupe16.row(btne29, btne30)
        bot.send_message(callback.message.chat.id,'Belarusian State University of Physical Culture in Minsk', reply_markup=markupe16)
    elif callback.data == 'historybsupce':
            markupe17 = types.InlineKeyboardMarkup()
            texte3 = (
                'Sports University in Minsk: Get Strong, Graduate a Champion\n'
                '\n'
                'Are you passionate about sports and want to turn it into a global career? The Belarusian State University of Physical Culture in Minsk is the place where Olympic champions are forged. This unique university offers specialized academic programs in Sports Coaching, Sports Management, Physiotherapy, and Rehabilitation. Study in Olympic-level facilities under expert coaches, and combine your passion with your degree. With our company, your professional sprint towards gold starts right here.')
            bot.send_message(callback.message.chat.id, texte3, reply_markup=markupe17)
    elif callback.data == 'fakultete2':
        markupe18 = types.InlineKeyboardMarkup()
        btne31 = types.InlineKeyboardButton('Faculty of Sports Pedagogy for Team Sports and Martial Arts', callback_data='TeamSportsandMartialArtse')
        markupe18.row(btne31)
        btne32 = types.InlineKeyboardButton('Faculty of Sports Pedagogy for Mass Sports', callback_data='MassSportse')
        markupe18.row(btne32)
        btne33 = types.InlineKeyboardButton('Faculty of Health Physical Education', callback_data='PhysicalEducatione')
        markupe18.row(btne33)
        btne34 = types.InlineKeyboardButton('Faculty of Sports, Tourism and Hospitality Management', callback_data='TourismandHospitalityManagemente')
        markupe18.row(btne34)
        bot.send_message(callback.message.chat.id, 'Faculties', reply_markup=markupe18)

    elif callback.data == 'TeamSportsandMartialArtse':
        # Создаём клавиатуру с кнопкой (пример)
        markupe19 = types.InlineKeyboardMarkup()
       # button = types.InlineKeyboardButton("Назад", callback_data='back')
        #markup7.add(button)

        # Путь к фото (относительно папки запуска скрипта)
        photo_path = ""
        try:
            with open(photo_path, 'rb') as f:
                bot.send_photo(
                    chat_id=callback.message.chat.id,
                    photo=f,
                    reply_markup=markupe19
                )
        except FileNotFoundError:
            bot.send_message(
                chat_id=callback.message.chat.id,
                text="Error!"
            )
    elif callback.data == 'MassSportse':
        # Создаём клавиатуру с кнопкой (пример)
        markupe20 = types.InlineKeyboardMarkup()
       # button = types.InlineKeyboardButton("Назад", callback_data='back')
        #markup7.add(button)

        # Путь к фото (относительно папки запуска скрипта)
        photo_path = ""
        try:
            with open(photo_path, 'rb') as f:
                bot.send_photo(
                    chat_id=callback.message.chat.id,
                    photo=f,
                    reply_markup=markupe20
                )
        except FileNotFoundError:
            bot.send_message(
                chat_id=callback.message.chat.id,
                text="Error!"
            )
    elif callback.data == 'PhysicalEducatione':
        # Создаём клавиатуру с кнопкой (пример)
        markupe21 = types.InlineKeyboardMarkup()
       # button = types.InlineKeyboardButton("Назад", callback_data='back')
        #markup7.add(button)

        # Путь к фото (относительно папки запуска скрипта)
        photo_path = ""
        try:
            with open(photo_path, 'rb') as f:
                bot.send_photo(
                    chat_id=callback.message.chat.id,
                    photo=f,
                    reply_markup=markupe21
                )
        except FileNotFoundError:
            bot.send_message(
                chat_id=callback.message.chat.id,
                text="Error!"
            )
    elif callback.data == 'TourismandHospitalityManagemente':
        # Создаём клавиатуру с кнопкой (пример)
        markupe22 = types.InlineKeyboardMarkup()
       # button = types.InlineKeyboardButton("Назад", callback_data='back')
        #markup7.add(button)

        # Путь к фото (относительно папки запуска скрипта)
        photo_path = ""
        try:
            with open(photo_path, 'rb') as f:
                bot.send_photo(
                    chat_id=callback.message.chat.id,
                    photo=f,
                    reply_markup=markupe22
                )
        except FileNotFoundError:
            bot.send_message(
                chat_id=callback.message.chat.id,
                text="Error!"
            )
   #ru
    elif callback.data == 'bsupcr':
        markupr16 = types.InlineKeyboardMarkup()
        btnr29 = types.InlineKeyboardButton('Об университете', callback_data='historybsupcr')
        btnr30 = types.InlineKeyboardButton('Факультеты', callback_data='fakultetr2')
        markupr16.row(btnr29, btnr30)
        bot.send_message(callback.message.chat.id,'Белорусский государственный университет физической культуры', reply_markup=markupr16)
    elif callback.data == 'historybsupcr':
            markupr17 = types.InlineKeyboardMarkup()
            textr3 = (
                'Спортивный университет в Минске: Стань сильным, стань чемпионом\n'
                '\n'
                'Вы увлечены спортом и хотите превратить его в международную карьеру? Белорусский государственный университет физической культуры в Минске — это место, где создают олимпийских чемпионов. Этот уникальный университет предлагает специализированные академические программы по спортивной тренировке, спортивному менеджменту, физиотерапии и реабилитации. Учитесь на объектах олимпийского уровня у экспертов-тренеров и объедините свою страсть с высшим образованием. С нашей компанией ваш профессиональный путь к золоту начинается здесь.')
            bot.send_message(callback.message.chat.id, textr3, reply_markup=markupr17)
    elif callback.data == 'fakultetr2':
        markupr18 = types.InlineKeyboardMarkup()
        btnr31 = types.InlineKeyboardButton('СПОРТИВНО-ПЕДАГОГИЧЕСКИЙ ФАКУЛЬТЕТ СПОРТИВНЫХ ИГР И ЕДИНОБОРСТВ', callback_data='TeamSportsandMartialArtsr')
        markupr18.row(btnr31)
        btnr32 = types.InlineKeyboardButton('СПОРТИВНО-ПЕДАГОГИЧЕСКИЙ ФАКУЛЬТЕТ МАССОВЫХ ВИДОВ СПОРТА (МВС)', callback_data='MassSportsr')
        markupr18.row(btnr32)
        btnr33 = types.InlineKeyboardButton('ФАКУЛЬТЕТ ОЗДОРОВИТЕЛЬНОЙ ФИЗИЧЕСКОЙ КУЛЬТУРЫ (ОФК)', callback_data='PhysicalEducationr')
        markupr18.row(btnr33)
        btnr34 = types.InlineKeyboardButton('ФАКУЛЬТЕТ МЕНЕДЖМЕНТА СПОРТА, ТУРИЗМА И ГОСТЕПРИИМСТВА', callback_data='TourismandHospitalityManagementr')
        markupr18.row(btnr34)
        bot.send_message(callback.message.chat.id, 'Факультеты', reply_markup=markupr18)

    elif callback.data == 'TeamSportsandMartialArtsr':
        # Создаём клавиатуру с кнопкой (пример)
        markupr19 = types.InlineKeyboardMarkup()
       # button = types.InlineKeyboardButton("Назад", callback_data='back')
        #markup7.add(button)

        # Путь к фото (относительно папки запуска скрипта)
        photo_path = ""
        try:
            with open(photo_path, 'rb') as f:
                bot.send_photo(
                    chat_id=callback.message.chat.id,
                    photo=f,
                    reply_markup=markupr19
                )
        except FileNotFoundError:
            bot.send_message(
                chat_id=callback.message.chat.id,
                text="Error!"
            )
    elif callback.data == 'MassSportsr':
        # Создаём клавиатуру с кнопкой (пример)
        markupr20 = types.InlineKeyboardMarkup()
       # button = types.InlineKeyboardButton("Назад", callback_data='back')
        #markup7.add(button)

        # Путь к фото (относительно папки запуска скрипта)
        photo_path = ""
        try:
            with open(photo_path, 'rb') as f:
                bot.send_photo(
                    chat_id=callback.message.chat.id,
                    photo=f,
                    reply_markup=markupr20
                )
        except FileNotFoundError:
            bot.send_message(
                chat_id=callback.message.chat.id,
                text="Error!"
            )
    elif callback.data == 'PhysicalEducationr':
        # Создаём клавиатуру с кнопкой (пример)
        markupr21 = types.InlineKeyboardMarkup()
       # button = types.InlineKeyboardButton("Назад", callback_data='back')
        #markup7.add(button)

        # Путь к фото (относительно папки запуска скрипта)
        photo_path = ""
        try:
            with open(photo_path, 'rb') as f:
                bot.send_photo(
                    chat_id=callback.message.chat.id,
                    photo=f,
                    reply_markup=markupr21
                )
        except FileNotFoundError:
            bot.send_message(
                chat_id=callback.message.chat.id,
                text="Error!"
            )
    elif callback.data == 'TourismandHospitalityManagementr':
        # Создаём клавиатуру с кнопкой (пример)
        markupr22 = types.InlineKeyboardMarkup()
       # button = types.InlineKeyboardButton("Назад", callback_data='back')
        #markup7.add(button)

        # Путь к фото (относительно папки запуска скрипта)
        photo_path = ""
        try:
            with open(photo_path, 'rb') as f:
                bot.send_photo(
                    chat_id=callback.message.chat.id,
                    photo=f,
                    reply_markup=markupr22
                )
        except FileNotFoundError:
            bot.send_message(
                chat_id=callback.message.chat.id,
                text="Error!"
            )
    #fr
    elif callback.data == 'bsupcf':
        markupf16 = types.InlineKeyboardMarkup()
        btnf29 = types.InlineKeyboardButton("À propos de l'université", callback_data='historybsupcf')
        btnf30 = types.InlineKeyboardButton('Facultés', callback_data='fakultetf2')
        markupf16.row(btnf29, btnf30)
        bot.send_message(callback.message.chat.id,"L'Université d'État de Culture Physique de Biélorussie à Minsk", reply_markup=markupf16)
    elif callback.data == 'historybsupcf':
            markupf17 = types.InlineKeyboardMarkup()
            textf3 = (
                "L'Université du Sport à Minsk : Deviens fort, deviens champion\n"
                "\n"
                "Vous êtes passionné de sport et souhaitez en faire une carrière internationale ? L'Université d'État de Culture Physique de Biélorussie à Minsk est l'endroit où se forgent les champions olympiques. Cette université unique propose des programmes académiques spécialisés en Entraînement Sportif, Management du Sport, Physiothérapie et Rééducation. Étudiez dans des installations de niveau olympique auprès d'entraîneurs experts, et alliez votre passion à votre diplôme. Avec notre entreprise, votre sprint professionnel vers l'or commence ici.")
            bot.send_message(callback.message.chat.id, textf3, reply_markup=markupf17)
    elif callback.data == 'fakultetf2':
        markupf18 = types.InlineKeyboardMarkup()
        btnf31 = types.InlineKeyboardButton('Faculté de pédagogie sportive pour les sports collectifs et les arts martiaux', callback_data='TeamSportsandMartialArtsf')
        markupf18.row(btnf31)
        btnf32 = types.InlineKeyboardButton('Faculté de pédagogie sportive pour les sports de masse', callback_data='MassSportsf')
        markupf18.row(btnf32)
        btnf33 = types.InlineKeyboardButton("Faculté d'éducation physique de santé", callback_data='PhysicalEducationf')
        markupf18.row(btnf33)
        btnf34 = types.InlineKeyboardButton("Faculté de management du sport, du tourisme et de l'hôtellerie", callback_data='TourismandHospitalityManagementf')
        markupf18.row(btnf34)
        bot.send_message(callback.message.chat.id, 'Facultés', reply_markup=markupf18)

    elif callback.data == 'TeamSportsandMartialArtsf':
        # Создаём клавиатуру с кнопкой (пример)
        markupf19 = types.InlineKeyboardMarkup()
       # button = types.InlineKeyboardButton("Назад", callback_data='back')
        #markup7.add(button)

        # Путь к фото (относительно папки запуска скрипта)
        photo_path = ""
        try:
            with open(photo_path, 'rb') as f:
                bot.send_photo(
                    chat_id=callback.message.chat.id,
                    photo=f,
                    reply_markup=markupf19
                )
        except FileNotFoundError:
            bot.send_message(
                chat_id=callback.message.chat.id,
                text="Error!"
            )
    elif callback.data == 'MassSportsf':
        # Создаём клавиатуру с кнопкой (пример)
        markupf20 = types.InlineKeyboardMarkup()
       # button = types.InlineKeyboardButton("Назад", callback_data='back')
        #markup7.add(button)

        # Путь к фото (относительно папки запуска скрипта)
        photo_path = ""
        try:
            with open(photo_path, 'rb') as f:
                bot.send_photo(
                    chat_id=callback.message.chat.id,
                    photo=f,
                    reply_markup=markupf20
                )
        except FileNotFoundError:
            bot.send_message(
                chat_id=callback.message.chat.id,
                text="Error!"
            )
    elif callback.data == 'PhysicalEducationf':
        # Создаём клавиатуру с кнопкой (пример)
        markupf21 = types.InlineKeyboardMarkup()
       # button = types.InlineKeyboardButton("Назад", callback_data='back')
        #markup7.add(button)

        # Путь к фото (относительно папки запуска скрипта)
        photo_path = ""
        try:
            with open(photo_path, 'rb') as f:
                bot.send_photo(
                    chat_id=callback.message.chat.id,
                    photo=f,
                    reply_markup=markupf21
                )
        except FileNotFoundError:
            bot.send_message(
                chat_id=callback.message.chat.id,
                text="Error!"
            )
    elif callback.data == 'TourismandHospitalityManagementf':
        # Создаём клавиатуру с кнопкой (пример)
        markupf22 = types.InlineKeyboardMarkup()
       # button = types.InlineKeyboardButton("Назад", callback_data='back')
        #markup7.add(button)

        # Путь к фото (относительно папки запуска скрипта)
        photo_path = ""
        try:
            with open(photo_path, 'rb') as f:
                bot.send_photo(
                    chat_id=callback.message.chat.id,
                    photo=f,
                    reply_markup=markupf22
                )
        except FileNotFoundError:
            bot.send_message(
                chat_id=callback.message.chat.id,
                text="Error!"
            )

#Engineerings
     #ar
    elif callback.data == 'Engineera':
        markupa23 = types.InlineKeyboardMarkup()
        btna35 = types.InlineKeyboardButton('الجامعة البيلاروسية الحكومية للمعلوماتية والالكترونيات الراديوية (العاصمة مينسك)', callback_data='bsuira')
        markupa23.row(btna35)
        btna36 = types.InlineKeyboardButton('جامعة غومل الحكومية للتقنيات سوخوي (مدينة غومل)', callback_data='gstua')
        markupa23.row(btna36)
        bot.send_message(callback.message.chat.id, 'الهندسات', reply_markup=markupa23)
    #en
    elif callback.data == 'Engineere':
        markupe23 = types.InlineKeyboardMarkup()
        btne35 = types.InlineKeyboardButton('Belarusian State University of Informatics and Radioelectronics (capital Minsk)', callback_data='bsuire')
        markupe23.row(btne35)
        btne36 = types.InlineKeyboardButton('Sukhoi Gomel State Technical University (Gomel)', callback_data='gstue')
        markupe23.row(btne36)
        bot.send_message(callback.message.chat.id, 'Engineerings', reply_markup=markupe23)
    #ru
    elif callback.data == 'Engineerr':
        markupr23 = types.InlineKeyboardMarkup()
        btnr35 = types.InlineKeyboardButton('Белорусский государственный университет информатики и радиоэлектроники', callback_data='bsuirr')
        markupr23.row(btnr35)
        btnr36 = types.InlineKeyboardButton('Гомельский государственный технический университет имени П.О. Сухого', callback_data='gstur')
        markupr23.row(btnr36)
        bot.send_message(callback.message.chat.id, 'Инженерия', reply_markup=markupr23)
    #fr
    elif callback.data == 'Engineerf':
        markupf23 = types.InlineKeyboardMarkup()
        btnf35 = types.InlineKeyboardButton("Université d'État biélorusse d'informatique et de radioélectronique (capitale Minsk)", callback_data='bsuirf')
        markupf23.row(btnf35)
        btnf36 = types.InlineKeyboardButton("Université technique d'État de Gomel nommée d'après P.O. Soukhoï (Gomel)", callback_data='gstuf')
        markupf23.row(btnf36)
        bot.send_message(callback.message.chat.id, 'Ingénieries', reply_markup=markupf23)

#BSUIR
    #ar
    elif callback.data == 'bsuira':
        markupa24 = types.InlineKeyboardMarkup()
        btna37 = types.InlineKeyboardButton('نبذة عن الجامعة', callback_data='historybsuira')
        btna38 = types.InlineKeyboardButton('الكليات', callback_data='fakulteta3')
        markupa24.row(btna37, btna38)
        bot.send_message(callback.message.chat.id,'الجامعة البيلاروسية الحكومية للمعلوماتية والالكترونيات الراديوية', reply_markup=markupa24)
    elif callback.data == 'historybsuira':
            markupa25 = types.InlineKeyboardMarkup()
            texta4 = (
                'جامعة BSUIR: حيث يولد قادة التكنولوجيا\n'
                '\n'
                'هل تحلم بأن تصبح خبيراً في الذكاء الاصطناعي، أو مهندس برمجيات في كبرى الشركات العالمية؟ جامعة BSUIR هي وجهتك المثالية. إنها القلعة التقنية الأولى في بيلاروسيا، والمتخصصة في تكنولوجيا المعلومات، والإلكترونيات، والاتصالات. هنا، ستدرس على أيدي نخبة من الأساتذة، وتتخرج بشهادة معترف بها عالمياً تفتح لك أبواب شركات التكنولوجيا العملاقة. مع شركتنا، نضمن لك مقعدك في هذه الجامعة الرائدة، لتبدأ رحلتك نحو القمة.')
            bot.send_message(callback.message.chat.id, texta4, reply_markup=markupa25)
    elif callback.data == 'fakulteta3':
        markupa26 = types.InlineKeyboardMarkup()
        btna39 = types.InlineKeyboardButton('كلية التصميم الحاسوبي', callback_data='ComputerDesigna')
        markupa26.row(btna39)
        btna40 = types.InlineKeyboardButton('كلية تكنولوجيا المعلومات والإدارة', callback_data='TechnologiesandManagementa')
        markupa26.row(btna40)
        btna41 = types.InlineKeyboardButton('كلية الهندسة الراديوية والإلكترونيات', callback_data='RadioEngineeringandElectronicsa')
        markupa26.row(btna41)
        btna42 = types.InlineKeyboardButton('كلية أنظمة وشبكات الحاسوب', callback_data='ComputerSystemsandNetworksa')
        markupa26.row(btna42)
        btna43 = types.InlineKeyboardButton('كلية أمن المعلومات', callback_data='InformationSecuritya')
        markupa26.row(btna43)
        btna44 = types.InlineKeyboardButton('كلية الهندسة والاقتصاد', callback_data='EngineeringandEconomicsa')
        markupa26.row(btna44)
        bot.send_message(callback.message.chat.id, 'الكليات', reply_markup=markupa26)

    elif callback.data == 'ComputerDesigna':
        # Создаём клавиатуру с кнопкой (пример)
        markupa27 = types.InlineKeyboardMarkup()
       # button = types.InlineKeyboardButton("Назад", callback_data='back')
        #markup7.add(button)

        # Путь к фото (относительно папки запуска скрипта)
        photo_path = "image/BSUIRComputerDesign.png"
        try:
            with open(photo_path, 'rb') as f:
                bot.send_photo(
                    chat_id=callback.message.chat.id,
                    photo=f,
                    reply_markup=markupa27
                )
        except FileNotFoundError:
            bot.send_message(
                chat_id=callback.message.chat.id,
                text="Error!"
            )
    elif callback.data == 'TechnologiesandManagementa':
        # Создаём клавиатуру с кнопкой (пример)
        markupa28 = types.InlineKeyboardMarkup()
       # button = types.InlineKeyboardButton("Назад", callback_data='back')
        #markup7.add(button)

        # Путь к фото (относительно папки запуска скрипта)
        photo_path = "image/BSUIR TechnologiesandManagement.png"
        try:
            with open(photo_path, 'rb') as f:
                bot.send_photo(
                    chat_id=callback.message.chat.id,
                    photo=f,
                    reply_markup=markupa28
                )
        except FileNotFoundError:
            bot.send_message(
                chat_id=callback.message.chat.id,
                text="Error!"
            )
    elif callback.data == 'RadioEngineeringandElectronicsa':
        # Создаём клавиатуру с кнопкой (пример)
        markupa29 = types.InlineKeyboardMarkup()
       # button = types.InlineKeyboardButton("Назад", callback_data='back')
        #markup7.add(button)

        # Путь к фото (относительно папки запуска скрипта)
        photo_path = "image/BSUIR RadioEngineeringandElectronicsa.png"
        try:
            with open(photo_path, 'rb') as f:
                bot.send_photo(
                    chat_id=callback.message.chat.id,
                    photo=f,
                    reply_markup=markupa29
                )
        except FileNotFoundError:
            bot.send_message(
                chat_id=callback.message.chat.id,
                text="Error!"
            )
    elif callback.data == 'ComputerSystemsandNetworksa':
        # Создаём клавиатуру с кнопкой (пример)
        markupa30 = types.InlineKeyboardMarkup()
       # button = types.InlineKeyboardButton("Назад", callback_data='back')
        #markup7.add(button)

        # Путь к фото (относительно папки запуска скрипта)
        photo_path = "image/BSUIR ComputerSystemsandNetworksa.png"
        try:
            with open(photo_path, 'rb') as f:
                bot.send_photo(
                    chat_id=callback.message.chat.id,
                    photo=f,
                    reply_markup=markupa30
                )
        except FileNotFoundError:
            bot.send_message(
                chat_id=callback.message.chat.id,
                text="Error!"
            )
    elif callback.data == 'InformationSecuritya':
        # Создаём клавиатуру с кнопкой (пример)
        markupa31 = types.InlineKeyboardMarkup()
       # button = types.InlineKeyboardButton("Назад", callback_data='back')
        #markup7.add(button)

        # Путь к фото (относительно папки запуска скрипта)
        photo_path = "image/BSUIR InformationSecuritya.png"
        try:
            with open(photo_path, 'rb') as f:
                bot.send_photo(
                    chat_id=callback.message.chat.id,
                    photo=f,
                    reply_markup=markupa31
                )
        except FileNotFoundError:
            bot.send_message(
                chat_id=callback.message.chat.id,
                text="Error!"
            )
    elif callback.data == 'EngineeringandEconomicsa':
        # Создаём клавиатуру с кнопкой (пример)
        markupa32 = types.InlineKeyboardMarkup()
       # button = types.InlineKeyboardButton("Назад", callback_data='back')
        #markup7.add(button)

        # Путь к фото (относительно папки запуска скрипта)
        photo_path = "image/BSUIR EngineeringandEconomicsa.png"
        try:
            with open(photo_path, 'rb') as f:
                bot.send_photo(
                    chat_id=callback.message.chat.id,
                    photo=f,
                    reply_markup=markupa32
                )
        except FileNotFoundError:
            bot.send_message(
                chat_id=callback.message.chat.id,
                text="Error!"
            )
    #en
    elif callback.data == 'bsuire':
        markupe24 = types.InlineKeyboardMarkup()
        btne37 = types.InlineKeyboardButton('About the University', callback_data='historybsuire')
        btne38 = types.InlineKeyboardButton('Faculties', callback_data='fakultete3')
        markupe24.row(btne37, btne38)
        bot.send_message(callback.message.chat.id,'Belarusian State University of Informatics and Radioelectronics', reply_markup=markupe24)
    elif callback.data == 'historybsuire':
            markupe25 = types.InlineKeyboardMarkup()
            texte4 = (
                'BSUIR: Where Tech Leaders Are Born\n'
                '\n'
                'Do you dream of becoming an expert in Artificial Intelligence or a software engineer at a top global company? BSUIR is your ideal destination. It is the premier tech powerhouse of Belarus, specializing in Information Technology, Electronics, and Communications. Here, you will learn from top-tier professors and graduate with a globally recognized degree that opens doors to tech giants. With our company, we guarantee your place at this leading university, so you can start your journey to the top.')
            bot.send_message(callback.message.chat.id, texte4, reply_markup=markupe25)
    elif callback.data == 'fakultete3':
        markupe26 = types.InlineKeyboardMarkup()
        btne39 = types.InlineKeyboardButton('Faculty of Computer Design', callback_data='ComputerDesigne')
        markupe26.row(btne39)
        btne40 = types.InlineKeyboardButton('Faculty of Information Technologies and Management', callback_data='TechnologiesandManagemente')
        markupe26.row(btne40)
        btne41 = types.InlineKeyboardButton('Faculty of Radio Engineering and Electronics', callback_data='RadioEngineeringandElectronicse')
        markupe26.row(btne41)
        btne42 = types.InlineKeyboardButton('Faculty of Computer Systems and Networks', callback_data='ComputerSystemsandNetworkse')
        markupe26.row(btne42)
        btne43 = types.InlineKeyboardButton('Faculty of Information Security', callback_data='InformationSecuritye')
        markupe26.row(btne43)
        btne44 = types.InlineKeyboardButton('Faculty of Engineering and Economics', callback_data='EngineeringandEconomicse')
        markupe26.row(btne44)
        bot.send_message(callback.message.chat.id, 'Faculties', reply_markup=markupe26)

    elif callback.data == 'ComputerDesigne':
        # Создаём клавиатуру с кнопкой (пример)
        markupe27 = types.InlineKeyboardMarkup()
       # button = types.InlineKeyboardButton("Назад", callback_data='back')
        #markup7.add(button)

        # Путь к фото (относительно папки запуска скрипта)
        photo_path = ""
        try:
            with open(photo_path, 'rb') as f:
                bot.send_photo(
                    chat_id=callback.message.chat.id,
                    photo=f,
                    reply_markup=markupe27
                )
        except FileNotFoundError:
            bot.send_message(
                chat_id=callback.message.chat.id,
                text="Error!"
            )
    elif callback.data == 'TechnologiesandManagemente':
        # Создаём клавиатуру с кнопкой (пример)
        markupe28 = types.InlineKeyboardMarkup()
       # button = types.InlineKeyboardButton("Назад", callback_data='back')
        #markup7.add(button)

        # Путь к фото (относительно папки запуска скрипта)
        photo_path = ""
        try:
            with open(photo_path, 'rb') as f:
                bot.send_photo(
                    chat_id=callback.message.chat.id,
                    photo=f,
                    reply_markup=markupe28
                )
        except FileNotFoundError:
            bot.send_message(
                chat_id=callback.message.chat.id,
                text="Error!"
            )
    elif callback.data == 'RadioEngineeringandElectronicse':
        # Создаём клавиатуру с кнопкой (пример)
        markupe29 = types.InlineKeyboardMarkup()
       # button = types.InlineKeyboardButton("Назад", callback_data='back')
        #markup7.add(button)

        # Путь к фото (относительно папки запуска скрипта)
        photo_path = ""
        try:
            with open(photo_path, 'rb') as f:
                bot.send_photo(
                    chat_id=callback.message.chat.id,
                    photo=f,
                    reply_markup=markupe29
                )
        except FileNotFoundError:
            bot.send_message(
                chat_id=callback.message.chat.id,
                text="Error!"
            )
    elif callback.data == 'ComputerSystemsandNetworkse':
        # Создаём клавиатуру с кнопкой (пример)
        markupe30 = types.InlineKeyboardMarkup()
       # button = types.InlineKeyboardButton("Назад", callback_data='back')
        #markup7.add(button)

        # Путь к фото (относительно папки запуска скрипта)
        photo_path = ""
        try:
            with open(photo_path, 'rb') as f:
                bot.send_photo(
                    chat_id=callback.message.chat.id,
                    photo=f,
                    reply_markup=markupe30
                )
        except FileNotFoundError:
            bot.send_message(
                chat_id=callback.message.chat.id,
                text="Error!"
            )
    elif callback.data == 'InformationSecuritye':
        # Создаём клавиатуру с кнопкой (пример)
        markupe31 = types.InlineKeyboardMarkup()
       # button = types.InlineKeyboardButton("Назад", callback_data='back')
        #markup7.add(button)

        # Путь к фото (относительно папки запуска скрипта)
        photo_path = ""
        try:
            with open(photo_path, 'rb') as f:
                bot.send_photo(
                    chat_id=callback.message.chat.id,
                    photo=f,
                    reply_markup=markupe31
                )
        except FileNotFoundError:
            bot.send_message(
                chat_id=callback.message.chat.id,
                text="Error!"
            )
    elif callback.data == 'EngineeringandEconomicse':
        # Создаём клавиатуру с кнопкой (пример)
        markupe32 = types.InlineKeyboardMarkup()
       # button = types.InlineKeyboardButton("Назад", callback_data='back')
        #markup7.add(button)

        # Путь к фото (относительно папки запуска скрипта)
        photo_path = ""
        try:
            with open(photo_path, 'rb') as f:
                bot.send_photo(
                    chat_id=callback.message.chat.id,
                    photo=f,
                    reply_markup=markupe32
                )
        except FileNotFoundError:
            bot.send_message(
                chat_id=callback.message.chat.id,
                text="Error!"
            )
    #ru
    elif callback.data == 'bsuirr':
        markupr24 = types.InlineKeyboardMarkup()
        btnr37 = types.InlineKeyboardButton('Об университете', callback_data='historybsuirr')
        btnr38 = types.InlineKeyboardButton('Факультеты', callback_data='fakultetr3')
        markupr24.row(btnr37, btnr38)
        bot.send_message(callback.message.chat.id,'Белорусский государственный университет информатики и радиоэлектроники', reply_markup=markupr24)
    elif callback.data == 'historybsuirr':
            markupr25 = types.InlineKeyboardMarkup()
            textr4 = (
                'БГУИР: Где рождаются лидеры технологий\n'
                '\n'
                'Мечтаете стать экспертом в области искусственного интеллекта или инженером-программистом в ведущей мировой компании? БГУИР — это ваш идеальный выбор. Это главная техническая кузница Беларуси, специализирующаяся на информационных технологиях, электронике и связи. Здесь вы будете учиться у лучших профессоров и получите диплом, признаваемый во всём мире, который откроет вам двери в IT-гиганты. С нашей компанией мы гарантируем вам место в этом ведущем университете, чтобы начать ваш путь к вершине.')
            bot.send_message(callback.message.chat.id, textr4, reply_markup=markupr25)
    elif callback.data == 'fakultetr3':
        markupr26 = types.InlineKeyboardMarkup()
        btnr39 = types.InlineKeyboardButton('Факультет компьютерного проектирования', callback_data='ComputerDesignr')
        markupr26.row(btnr39)
        btnr40 = types.InlineKeyboardButton('Факультет информационных технологий и управления', callback_data='TechnologiesandManagementr')
        markupr26.row(btnr40)
        btnr41 = types.InlineKeyboardButton('Факультет радиотехники и электроники', callback_data='RadioEngineeringandElectronicsr')
        markupr26.row(btnr41)
        btnr42 = types.InlineKeyboardButton('Факультет компьютерных систем и сетей', callback_data='ComputerSystemsandNetworksr')
        markupr26.row(btnr42)
        btnr43 = types.InlineKeyboardButton('Факультет информационной безопасности', callback_data='InformationSecurityr')
        markupr26.row(btnr43)
        btnr44 = types.InlineKeyboardButton('Инженерно-экономический факультет', callback_data='EngineeringandEconomicsr')
        markupr26.row(btnr44)
        bot.send_message(callback.message.chat.id, 'Факультеты', reply_markup=markupr26)

    elif callback.data == 'ComputerDesignr':
        # Создаём клавиатуру с кнопкой (пример)
        markupr27 = types.InlineKeyboardMarkup()
       # button = types.InlineKeyboardButton("Назад", callback_data='back')
        #markup7.add(button)

        # Путь к фото (относительно папки запуска скрипта)
        photo_path = ""
        try:
            with open(photo_path, 'rb') as f:
                bot.send_photo(
                    chat_id=callback.message.chat.id,
                    photo=f,
                    reply_markup=markupr27
                )
        except FileNotFoundError:
            bot.send_message(
                chat_id=callback.message.chat.id,
                text="Error!"
            )
    elif callback.data == 'TechnologiesandManagementr':
        # Создаём клавиатуру с кнопкой (пример)
        markupr28 = types.InlineKeyboardMarkup()
       # button = types.InlineKeyboardButton("Назад", callback_data='back')
        #markup7.add(button)

        # Путь к фото (относительно папки запуска скрипта)
        photo_path = ""
        try:
            with open(photo_path, 'rb') as f:
                bot.send_photo(
                    chat_id=callback.message.chat.id,
                    photo=f,
                    reply_markup=markupr28
                )
        except FileNotFoundError:
            bot.send_message(
                chat_id=callback.message.chat.id,
                text="Error!"
            )
    elif callback.data == 'RadioEngineeringandElectronicsr':
        # Создаём клавиатуру с кнопкой (пример)
        markupr29 = types.InlineKeyboardMarkup()
       # button = types.InlineKeyboardButton("Назад", callback_data='back')
        #markup7.add(button)

        # Путь к фото (относительно папки запуска скрипта)
        photo_path = ""
        try:
            with open(photo_path, 'rb') as f:
                bot.send_photo(
                    chat_id=callback.message.chat.id,
                    photo=f,
                    reply_markup=markupr29
                )
        except FileNotFoundError:
            bot.send_message(
                chat_id=callback.message.chat.id,
                text="Error!"
            )
    elif callback.data == 'ComputerSystemsandNetworksr':
        # Создаём клавиатуру с кнопкой (пример)
        markupr30 = types.InlineKeyboardMarkup()
       # button = types.InlineKeyboardButton("Назад", callback_data='back')
        #markup7.add(button)

        # Путь к фото (относительно папки запуска скрипта)
        photo_path = ""
        try:
            with open(photo_path, 'rb') as f:
                bot.send_photo(
                    chat_id=callback.message.chat.id,
                    photo=f,
                    reply_markup=markupr30
                )
        except FileNotFoundError:
            bot.send_message(
                chat_id=callback.message.chat.id,
                text="Error!"
            )
    elif callback.data == 'InformationSecurityr':
        # Создаём клавиатуру с кнопкой (пример)
        markupr31 = types.InlineKeyboardMarkup()
       # button = types.InlineKeyboardButton("Назад", callback_data='back')
        #markup7.add(button)

        # Путь к фото (относительно папки запуска скрипта)
        photo_path = ""
        try:
            with open(photo_path, 'rb') as f:
                bot.send_photo(
                    chat_id=callback.message.chat.id,
                    photo=f,
                    reply_markup=markupr31
                )
        except FileNotFoundError:
            bot.send_message(
                chat_id=callback.message.chat.id,
                text="Error!"
            )
    elif callback.data == 'EngineeringandEconomicsr':
        # Создаём клавиатуру с кнопкой (пример)
        markupr32 = types.InlineKeyboardMarkup()
       # button = types.InlineKeyboardButton("Назад", callback_data='back')
        #markup7.add(button)

        # Путь к фото (относительно папки запуска скрипта)
        photo_path = ""
        try:
            with open(photo_path, 'rb') as f:
                bot.send_photo(
                    chat_id=callback.message.chat.id,
                    photo=f,
                    reply_markup=markupr32
                )
        except FileNotFoundError:
            bot.send_message(
                chat_id=callback.message.chat.id,
                text="Error!"
            )
    #fr
    elif callback.data == 'bsuirf':
        markupf24 = types.InlineKeyboardMarkup()
        btnf37 = types.InlineKeyboardButton("À propos de l'université", callback_data='historybsuirf')
        btnf38 = types.InlineKeyboardButton('Facultés', callback_data='fakultetf3')
        markupf24.row(btnf37, btnf38)
        bot.send_message(callback.message.chat.id,"Université d'État biélorusse d'informatique et de radioélectronique", reply_markup=markupf24)
    elif callback.data == 'historybsuirf':
            markupf25 = types.InlineKeyboardMarkup()
            textf4 = (
                'BSUIR : Là où naissent les leaders de la technologie\n'
                '\n'
                "Rêvez-vous de devenir un expert en Intelligence Artificielle ou un ingénieur logiciel dans une grande entreprise mondiale ? BSUIR est votre destination idéale. C'est la principale pépinière technologique de Biélorussie, spécialisée dans les Technologies de l'Information, l'Électronique et les Communications. Vous y étudierez auprès des meilleurs professeurs et obtiendrez un diplôme reconnu mondialement, vous ouvrant les portes des géants de la tech. Avec notre entreprise, nous vous garantissons une place dans cette université de premier plan pour commencer votre ascension vers le sommet.")
            bot.send_message(callback.message.chat.id, textf4, reply_markup=markupf25)
    elif callback.data == 'fakultetf3':
        markupf26 = types.InlineKeyboardMarkup()
        btnf39 = types.InlineKeyboardButton('Faculté de conception informatique', callback_data='ComputerDesignf')
        markupf26.row(btnf39)
        btnf40 = types.InlineKeyboardButton("Faculté des technologies de l'information et de gestion", callback_data='TechnologiesandManagementf')
        markupf26.row(btnf40)
        btnf41 = types.InlineKeyboardButton("Faculté de radio-ingénierie et d'électronique", callback_data='RadioEngineeringandElectronicsf')
        markupf26.row(btnf41)
        btnf42 = types.InlineKeyboardButton("Faculté des systèmes et réseaux informatiques", callback_data='ComputerSystemsandNetworksf')
        markupf26.row(btnf42)
        btnf43 = types.InlineKeyboardButton("Faculté de la sécurité de l'information", callback_data='InformationSecurityf')
        markupf26.row(btnf43)
        btnf44 = types.InlineKeyboardButton("Faculté d'ingénierie et d'économie", callback_data='EngineeringandEconomicsf')
        markupf26.row(btnf44)
        bot.send_message(callback.message.chat.id, 'Facultés', reply_markup=markupf26)

    elif callback.data == 'ComputerDesignf':
        # Создаём клавиатуру с кнопкой (пример)
        markupf27 = types.InlineKeyboardMarkup()
       # button = types.InlineKeyboardButton("Назад", callback_data='back')
        #markup7.add(button)

        # Путь к фото (относительно папки запуска скрипта)
        photo_path = ""
        try:
            with open(photo_path, 'rb') as f:
                bot.send_photo(
                    chat_id=callback.message.chat.id,
                    photo=f,
                    reply_markup=markupf27
                )
        except FileNotFoundError:
            bot.send_message(
                chat_id=callback.message.chat.id,
                text="Error!"
            )
    elif callback.data == 'TechnologiesandManagementf':
        # Создаём клавиатуру с кнопкой (пример)
        markupf28 = types.InlineKeyboardMarkup()
       # button = types.InlineKeyboardButton("Назад", callback_data='back')
        #markup7.add(button)

        # Путь к фото (относительно папки запуска скрипта)
        photo_path = ""
        try:
            with open(photo_path, 'rb') as f:
                bot.send_photo(
                    chat_id=callback.message.chat.id,
                    photo=f,
                    reply_markup=markupf28
                )
        except FileNotFoundError:
            bot.send_message(
                chat_id=callback.message.chat.id,
                text="Error!"
            )
    elif callback.data == 'RadioEngineeringandElectronicsf':
        # Создаём клавиатуру с кнопкой (пример)
        markupf29 = types.InlineKeyboardMarkup()
       # button = types.InlineKeyboardButton("Назад", callback_data='back')
        #markup7.add(button)

        # Путь к фото (относительно папки запуска скрипта)
        photo_path = ""
        try:
            with open(photo_path, 'rb') as f:
                bot.send_photo(
                    chat_id=callback.message.chat.id,
                    photo=f,
                    reply_markup=markupf29
                )
        except FileNotFoundError:
            bot.send_message(
                chat_id=callback.message.chat.id,
                text="Error!"
            )
    elif callback.data == 'ComputerSystemsandNetworksf':
        # Создаём клавиатуру с кнопкой (пример)
        markupf30 = types.InlineKeyboardMarkup()
       # button = types.InlineKeyboardButton("Назад", callback_data='back')
        #markup7.add(button)

        # Путь к фото (относительно папки запуска скрипта)
        photo_path = ""
        try:
            with open(photo_path, 'rb') as f:
                bot.send_photo(
                    chat_id=callback.message.chat.id,
                    photo=f,
                    reply_markup=markupf30
                )
        except FileNotFoundError:
            bot.send_message(
                chat_id=callback.message.chat.id,
                text="Error!"
            )
    elif callback.data == 'InformationSecurityf':
        # Создаём клавиатуру с кнопкой (пример)
        markupf31 = types.InlineKeyboardMarkup()
       # button = types.InlineKeyboardButton("Назад", callback_data='back')
        #markup7.add(button)

        # Путь к фото (относительно папки запуска скрипта)
        photo_path = ""
        try:
            with open(photo_path, 'rb') as f:
                bot.send_photo(
                    chat_id=callback.message.chat.id,
                    photo=f,
                    reply_markup=markupf31
                )
        except FileNotFoundError:
            bot.send_message(
                chat_id=callback.message.chat.id,
                text="Error!"
            )
    elif callback.data == 'EngineeringandEconomicsf':
        # Создаём клавиатуру с кнопкой (пример)
        markupf32 = types.InlineKeyboardMarkup()
       # button = types.InlineKeyboardButton("Назад", callback_data='back')
        #markup7.add(button)

        # Путь к фото (относительно папки запуска скрипта)
        photo_path = ""
        try:
            with open(photo_path, 'rb') as f:
                bot.send_photo(
                    chat_id=callback.message.chat.id,
                    photo=f,
                    reply_markup=markupf32
                )
        except FileNotFoundError:
            bot.send_message(
                chat_id=callback.message.chat.id,
                text="Error!"
            )

#GSTU
    #ar
    elif callback.data == 'gstua':
        markupa33 = types.InlineKeyboardMarkup()
        btna45 = types.InlineKeyboardButton('نبذة عن الجامعة', callback_data='historygstua')
        btna46 = types.InlineKeyboardButton('الكليات', callback_data='fakulteta4')
        markupa33.row(btna45, btna46)
        bot.send_message(callback.message.chat.id,'جامعة غومل الحكومية للتقنيات سوخوي', reply_markup=markupa33)
    elif callback.data == 'historygstua':
            markupa34 = types.InlineKeyboardMarkup()
            texta5 = (
                'جامعة غومل التقنية: مزيج الابتكار والفرص بأسعار تنافسية\n'
                '\n'
                'في مدينة غومل الهادئة والآمنة، تقع جامعة المستقبل. جامعة غومل الحكومية للتقنيات (GSTU) هي خيارك الذكي إذا كنت تبحث عن تعليم هندسي وتقني عالي الجودة بتكاليف اقتصادية جداً. تتميز الجامعة ببرامجها العملية القوية في الهندسة الميكانيكية، وتكنولوجيا المعلومات، والطاقة. هنا، ستتعلم داخل قاعات حديثة، وتتدرب عملياً في مصانع وشركات حقيقية. مع شركتنا، نجعل حلمك الدراسي في غومل واقعاً ميسوراً، بكل سهولة وأمان')
            bot.send_message(callback.message.chat.id, texta5, reply_markup=markupa34)
    elif callback.data == 'fakulteta4':
        markupa35 = types.InlineKeyboardMarkup()
        btna47 = types.InlineKeyboardButton('كلية العلوم الإنسانية والاقتصاد', callback_data='HumanitiesandEconomicsa')
        markupa35.row(btna47)
        btna48 = types.InlineKeyboardButton('كلية الهندسة الميكانيكية', callback_data='MechanicalEngineeringa')
        markupa35.row(btna48)
        btna49 = types.InlineKeyboardButton('كلية الهندسة الميكانيكية والتكنولوجية', callback_data='MechanicalandTechnologicalEngineeringa')
        markupa35.row(btna49)
        btna50 = types.InlineKeyboardButton('كلية النظم الآلية والمعلوماتية', callback_data='AutomatedandInformationSystemsa')
        markupa35.row(btna50)
        btna51 = types.InlineKeyboardButton('كلية الطاقة', callback_data='PowerEngineeringa')
        markupa35.row(btna51)
        bot.send_message(callback.message.chat.id, 'الكليات', reply_markup=markupa35)

    elif callback.data == 'HumanitiesandEconomicsa':
        # Создаём клавиатуру с кнопкой (пример)
        markupa36 = types.InlineKeyboardMarkup()
       # button = types.InlineKeyboardButton("Назад", callback_data='back')
        #markup7.add(button)

        # Путь к фото (относительно папки запуска скрипта)
        photo_path = "image/HumanitiesandEconomicsaGTSU.png"
        try:
            with open(photo_path, 'rb') as f:
                bot.send_photo(
                    chat_id=callback.message.chat.id,
                    photo=f,
                    reply_markup=markupa36
                )
        except FileNotFoundError:
            bot.send_message(
                chat_id=callback.message.chat.id,
                text="Error!"
            )
    elif callback.data == 'MechanicalEngineeringa':
        # Создаём клавиатуру с кнопкой (пример)
        markupa37 = types.InlineKeyboardMarkup()
       # button = types.InlineKeyboardButton("Назад", callback_data='back')
        #markup7.add(button)

        # Путь к фото (относительно папки запуска скрипта)
        photo_path = "image/MechanicalEngineeringa GSTU.png"
        try:
            with open(photo_path, 'rb') as f:
                bot.send_photo(
                    chat_id=callback.message.chat.id,
                    photo=f,
                    reply_markup=markupa37
                )
        except FileNotFoundError:
            bot.send_message(
                chat_id=callback.message.chat.id,
                text="Error!"
            )
    elif callback.data == 'MechanicalandTechnologicalEngineeringa':
        # Создаём клавиатуру с кнопкой (пример)
        markupa38 = types.InlineKeyboardMarkup()
       # button = types.InlineKeyboardButton("Назад", callback_data='back')
        #markup7.add(button)

        # Путь к фото (относительно папки запуска скрипта)
        photo_path = "image/MechanicalandTechnologicalEngineeringa GSTU.png"
        try:
            with open(photo_path, 'rb') as f:
                bot.send_photo(
                    chat_id=callback.message.chat.id,
                    photo=f,
                    reply_markup=markupa38
                )
        except FileNotFoundError:
            bot.send_message(
                chat_id=callback.message.chat.id,
                text="Error!"
            )
    elif callback.data == 'AutomatedandInformationSystemsa':
        # Создаём клавиатуру с кнопкой (пример)
        markupa39 = types.InlineKeyboardMarkup()
       # button = types.InlineKeyboardButton("Назад", callback_data='back')
        #markup7.add(button)

        # Путь к фото (относительно папки запуска скрипта)
        photo_path = "image/AutomatedandInformationSystemsa GSTU.png"
        try:
            with open(photo_path, 'rb') as f:
                bot.send_photo(
                    chat_id=callback.message.chat.id,
                    photo=f,
                    reply_markup=markupa39
                )
        except FileNotFoundError:
            bot.send_message(
                chat_id=callback.message.chat.id,
                text="Error!"
            )
    elif callback.data == 'PowerEngineeringa':
        # Создаём клавиатуру с кнопкой (пример)
        markupa40 = types.InlineKeyboardMarkup()
       # button = types.InlineKeyboardButton("Назад", callback_data='back')
        #markup7.add(button)

        # Путь к фото (относительно папки запуска скрипта)
        photo_path = "image/PowerEngineeringa GSTU.png"
        try:
            with open(photo_path, 'rb') as f:
                bot.send_photo(
                    chat_id=callback.message.chat.id,
                    photo=f,
                    reply_markup=markupa40
                )
        except FileNotFoundError:
            bot.send_message(
                chat_id=callback.message.chat.id,
                text="Error!"
            )
    #en
    elif callback.data == 'gstue':
        markupe33 = types.InlineKeyboardMarkup()
        btne45 = types.InlineKeyboardButton('About the University', callback_data='historygstue')
        btne46 = types.InlineKeyboardButton('Faculties', callback_data='fakultete4')
        markupe33.row(btne45, btne46)
        bot.send_message(callback.message.chat.id,'Sukhoi Gomel State Technical University', reply_markup=markupe33)
    elif callback.data == 'historygstue':
            markupe34 = types.InlineKeyboardMarkup()
            texte5 = (
                'GSTU: Innovation and Opportunity at an Affordable Price\n'
                '\n'
                'In the quiet and safe city of Gomel lies the university of the future. Gomel State Technical University (GSTU) is your smartest choice if you are looking for high-quality engineering and technical education at a very economical cost. The university is renowned for its strong hands-on programs in Mechanical Engineering, Information Technology, and Energy. Here, you will study in modern classrooms and train practically in real factories and companies. With our company, we make your dream of studying in Gomel an affordable reality, with ease and safety.')
            bot.send_message(callback.message.chat.id, texte5, reply_markup=markupe34)
    elif callback.data == 'fakultete4':
        markupe35 = types.InlineKeyboardMarkup()
        btne47 = types.InlineKeyboardButton('Faculty of Humanities and Economics', callback_data='HumanitiesandEconomicse')
        markupe35.row(btne47)
        btne48 = types.InlineKeyboardButton('Faculty of Mechanical Engineering', callback_data='MechanicalEngineeringe')
        markupe35.row(btne48)
        btne49 = types.InlineKeyboardButton('Faculty of Mechanical and Technological Engineering', callback_data='MechanicalandTechnologicalEngineeringe')
        markupe35.row(btne49)
        btne50 = types.InlineKeyboardButton('Faculty of Automated and Information Systems', callback_data='AutomatedandInformationSystemse')
        markupe35.row(btne50)
        btne51 = types.InlineKeyboardButton('Faculty of Power Engineering', callback_data='PowerEngineeringe')
        markupe35.row(btne51)
        bot.send_message(callback.message.chat.id, 'Faculties', reply_markup=markupe35)

    elif callback.data == 'HumanitiesandEconomicse':
        # Создаём клавиатуру с кнопкой (пример)
        markupe36 = types.InlineKeyboardMarkup()
       # button = types.InlineKeyboardButton("Назад", callback_data='back')
        #markup7.add(button)

        # Путь к фото (относительно папки запуска скрипта)
        photo_path = ""
        try:
            with open(photo_path, 'rb') as f:
                bot.send_photo(
                    chat_id=callback.message.chat.id,
                    photo=f,
                    reply_markup=markupe36
                )
        except FileNotFoundError:
            bot.send_message(
                chat_id=callback.message.chat.id,
                text="Error!"
            )
    elif callback.data == 'MechanicalEngineeringe':
        # Создаём клавиатуру с кнопкой (пример)
        markupe37 = types.InlineKeyboardMarkup()
       # button = types.InlineKeyboardButton("Назад", callback_data='back')
        #markup7.add(button)

        # Путь к фото (относительно папки запуска скрипта)
        photo_path = ""
        try:
            with open(photo_path, 'rb') as f:
                bot.send_photo(
                    chat_id=callback.message.chat.id,
                    photo=f,
                    reply_markup=markupe37
                )
        except FileNotFoundError:
            bot.send_message(
                chat_id=callback.message.chat.id,
                text="Error!"
            )
    elif callback.data == 'MechanicalandTechnologicalEngineeringe':
        # Создаём клавиатуру с кнопкой (пример)
        markupe38 = types.InlineKeyboardMarkup()
       # button = types.InlineKeyboardButton("Назад", callback_data='back')
        #markup7.add(button)

        # Путь к фото (относительно папки запуска скрипта)
        photo_path = ""
        try:
            with open(photo_path, 'rb') as f:
                bot.send_photo(
                    chat_id=callback.message.chat.id,
                    photo=f,
                    reply_markup=markupe38
                )
        except FileNotFoundError:
            bot.send_message(
                chat_id=callback.message.chat.id,
                text="Error!"
            )
    elif callback.data == 'AutomatedandInformationSystemse':
        # Создаём клавиатуру с кнопкой (пример)
        markupe39 = types.InlineKeyboardMarkup()
       # button = types.InlineKeyboardButton("Назад", callback_data='back')
        #markup7.add(button)

        # Путь к фото (относительно папки запуска скрипта)
        photo_path = ""
        try:
            with open(photo_path, 'rb') as f:
                bot.send_photo(
                    chat_id=callback.message.chat.id,
                    photo=f,
                    reply_markup=markupe39
                )
        except FileNotFoundError:
            bot.send_message(
                chat_id=callback.message.chat.id,
                text="Error!"
            )
    elif callback.data == 'PowerEngineeringe':
        # Создаём клавиатуру с кнопкой (пример)
        markupe40 = types.InlineKeyboardMarkup()
       # button = types.InlineKeyboardButton("Назад", callback_data='back')
        #markup7.add(button)

        # Путь к фото (относительно папки запуска скрипта)
        photo_path = ""
        try:
            with open(photo_path, 'rb') as f:
                bot.send_photo(
                    chat_id=callback.message.chat.id,
                    photo=f,
                    reply_markup=markupe40
                )
        except FileNotFoundError:
            bot.send_message(
                chat_id=callback.message.chat.id,
                text="Error!"
            )
    #ru
    elif callback.data == 'gstur':
        markupr33 = types.InlineKeyboardMarkup()
        btnr45 = types.InlineKeyboardButton('Об университете', callback_data='historygstur')
        btnr46 = types.InlineKeyboardButton('Факультеты', callback_data='fakultetr4')
        markupr33.row(btnr45, btnr46)
        bot.send_message(callback.message.chat.id,'Гомельский государственный технический университет имени П.О. Сухого', reply_markup=markupr33)
    elif callback.data == 'historygstur':
            markupr34 = types.InlineKeyboardMarkup()
            textr5 = (
                'ГГТУ: Инновации и возможности по доступной цене\n'
                '\n'
                'В тихом и безопасном городе Гомеле находится университет будущего. Гомельский государственный технический университет (ГГТУ) — ваш разумный выбор, если вы ищете качественное инженерно-техническое образование по очень экономичной стоимости. Университет славится своими сильными практическими программами в области машиностроения, информационных технологий и энергетики. Здесь вы будете учиться в современных аудиториях и проходить практику на реальных заводах и в компаниях. С нашей компанией мы сделаем вашу мечту об учёбе в Гомеле доступной, легко и безопасно.')
            bot.send_message(callback.message.chat.id, textr5, reply_markup=markupr34)
    elif callback.data == 'fakultetr4':
        markupr35 = types.InlineKeyboardMarkup()
        btnr47 = types.InlineKeyboardButton('Гуманитарно-экономический факультет', callback_data='HumanitiesandEconomicsr')
        markupr35.row(btnr47)
        btnr48 = types.InlineKeyboardButton('Машиностроительный факультет', callback_data='MechanicalEngineeringr')
        markupr35.row(btnr48)
        btnr49 = types.InlineKeyboardButton('Механико-технологический факультет', callback_data='MechanicalandTechnologicalEngineeringr')
        markupr35.row(btnr49)
        btnr50 = types.InlineKeyboardButton('Факультет автоматизированных и информационных систем', callback_data='AutomatedandInformationSystemsr')
        markupr35.row(btnr50)
        btnr51 = types.InlineKeyboardButton('Энергетический факультет', callback_data='PowerEngineeringr')
        markupr35.row(btnr51)
        bot.send_message(callback.message.chat.id, 'Факультеты', reply_markup=markupr35)

    elif callback.data == 'HumanitiesandEconomicsr':
        # Создаём клавиатуру с кнопкой (пример)
        markupr36 = types.InlineKeyboardMarkup()
       # button = types.InlineKeyboardButton("Назад", callback_data='back')
        #markup7.add(button)

        # Путь к фото (относительно папки запуска скрипта)
        photo_path = ""
        try:
            with open(photo_path, 'rb') as f:
                bot.send_photo(
                    chat_id=callback.message.chat.id,
                    photo=f,
                    reply_markup=markupr36
                )
        except FileNotFoundError:
            bot.send_message(
                chat_id=callback.message.chat.id,
                text="Error!"
            )
    elif callback.data == 'MechanicalEngineeringr':
        # Создаём клавиатуру с кнопкой (пример)
        markupr37 = types.InlineKeyboardMarkup()
       # button = types.InlineKeyboardButton("Назад", callback_data='back')
        #markup7.add(button)

        # Путь к фото (относительно папки запуска скрипта)
        photo_path = ""
        try:
            with open(photo_path, 'rb') as f:
                bot.send_photo(
                    chat_id=callback.message.chat.id,
                    photo=f,
                    reply_markup=markupr37
                )
        except FileNotFoundError:
            bot.send_message(
                chat_id=callback.message.chat.id,
                text="Error!"
            )
    elif callback.data == 'MechanicalandTechnologicalEngineeringr':
        # Создаём клавиатуру с кнопкой (пример)
        markupr38 = types.InlineKeyboardMarkup()
       # button = types.InlineKeyboardButton("Назад", callback_data='back')
        #markup7.add(button)

        # Путь к фото (относительно папки запуска скрипта)
        photo_path = ""
        try:
            with open(photo_path, 'rb') as f:
                bot.send_photo(
                    chat_id=callback.message.chat.id,
                    photo=f,
                    reply_markup=markupr38
                )
        except FileNotFoundError:
            bot.send_message(
                chat_id=callback.message.chat.id,
                text="Error!"
            )
    elif callback.data == 'AutomatedandInformationSystemsr':
        # Создаём клавиатуру с кнопкой (пример)
        markupr39 = types.InlineKeyboardMarkup()
       # button = types.InlineKeyboardButton("Назад", callback_data='back')
        #markup7.add(button)

        # Путь к фото (относительно папки запуска скрипта)
        photo_path = ""
        try:
            with open(photo_path, 'rb') as f:
                bot.send_photo(
                    chat_id=callback.message.chat.id,
                    photo=f,
                    reply_markup=markupr39
                )
        except FileNotFoundError:
            bot.send_message(
                chat_id=callback.message.chat.id,
                text="Error!"
            )
    elif callback.data == 'PowerEngineeringr':
        # Создаём клавиатуру с кнопкой (пример)
        markupr40 = types.InlineKeyboardMarkup()
       # button = types.InlineKeyboardButton("Назад", callback_data='back')
        #markup7.add(button)

        # Путь к фото (относительно папки запуска скрипта)
        photo_path = ""
        try:
            with open(photo_path, 'rb') as f:
                bot.send_photo(
                    chat_id=callback.message.chat.id,
                    photo=f,
                    reply_markup=markupr40
                )
        except FileNotFoundError:
            bot.send_message(
                chat_id=callback.message.chat.id,
                text="Error!"
            )
    #fr
    elif callback.data == 'gstuf':
        markupf33 = types.InlineKeyboardMarkup()
        btnf45 = types.InlineKeyboardButton("À propos de l'université", callback_data='historygstuf')
        btnf46 = types.InlineKeyboardButton('Facultés', callback_data='fakultetf4')
        markupf33.row(btnf45, btnf46)
        bot.send_message(callback.message.chat.id,"Université technique d'État de Gomel nommée d'après P.O. Soukhoï", reply_markup=markupf33)
    elif callback.data == 'historygstuf':
            markupf34 = types.InlineKeyboardMarkup()
            textf5 = (
                "GSTU : Innovation et opportunités à un prix abordable\n"
                '\n'
                "Dans la ville calme et sûre de Gomel se trouve l'université du futur. L'Université Technique d'État de Gomel (GSTU) est votre choix le plus judicieux si vous recherchez une formation d'ingénieur et technique de haute qualité à un coût très économique. L'université est réputée pour ses solides programmes pratiques en Génie Mécanique, Technologies de l'Information et Énergie. Ici, vous étudierez dans des salles de classe modernes et vous vous entraînerez dans de vraies usines et entreprises. Avec notre société, nous faisons de votre rêve d'étudier à Gomel une réalité abordable, en toute simplicité et sécurité.")
            bot.send_message(callback.message.chat.id, textf5, reply_markup=markupf34)
    elif callback.data == 'fakultetf4':
        markupf35 = types.InlineKeyboardMarkup()
        btnf47 = types.InlineKeyboardButton("Faculté des sciences humaines et économiques", callback_data='HumanitiesandEconomicsf')
        markupf35.row(btnf47)
        btnf48 = types.InlineKeyboardButton("Faculté de génie mécanique", callback_data='MechanicalEngineeringf')
        markupf35.row(btnf48)
        btnf49 = types.InlineKeyboardButton("Faculté de génie mécanique et technologique", callback_data='MechanicalandTechnologicalEngineeringf')
        markupf35.row(btnf49)
        btnf50 = types.InlineKeyboardButton("Faculté des systèmes automatisés et informatiques", callback_data='AutomatedandInformationSystemsf')
        markupf35.row(btnf50)
        btnf51 = types.InlineKeyboardButton("Faculté d'énergie", callback_data='PowerEngineeringf')
        markupf35.row(btnf51)
        bot.send_message(callback.message.chat.id, "Facultés", reply_markup=markupf35)

    elif callback.data == 'HumanitiesandEconomicsf':
        # Создаём клавиатуру с кнопкой (пример)
        markupf36 = types.InlineKeyboardMarkup()
       # button = types.InlineKeyboardButton("Назад", callback_data='back')
        #markup7.add(button)

        # Путь к фото (относительно папки запуска скрипта)
        photo_path = ""
        try:
            with open(photo_path, 'rb') as f:
                bot.send_photo(
                    chat_id=callback.message.chat.id,
                    photo=f,
                    reply_markup=markupf36
                )
        except FileNotFoundError:
            bot.send_message(
                chat_id=callback.message.chat.id,
                text="Error!"
            )
    elif callback.data == 'MechanicalEngineeringf':
        # Создаём клавиатуру с кнопкой (пример)
        markupf37 = types.InlineKeyboardMarkup()
       # button = types.InlineKeyboardButton("Назад", callback_data='back')
        #markup7.add(button)

        # Путь к фото (относительно папки запуска скрипта)
        photo_path = ""
        try:
            with open(photo_path, 'rb') as f:
                bot.send_photo(
                    chat_id=callback.message.chat.id,
                    photo=f,
                    reply_markup=markupf37
                )
        except FileNotFoundError:
            bot.send_message(
                chat_id=callback.message.chat.id,
                text="Error!"
            )
    elif callback.data == 'MechanicalandTechnologicalEngineeringf':
        # Создаём клавиатуру с кнопкой (пример)
        markupf38 = types.InlineKeyboardMarkup()
       # button = types.InlineKeyboardButton("Назад", callback_data='back')
        #markup7.add(button)

        # Путь к фото (относительно папки запуска скрипта)
        photo_path = ""
        try:
            with open(photo_path, 'rb') as f:
                bot.send_photo(
                    chat_id=callback.message.chat.id,
                    photo=f,
                    reply_markup=markupf38
                )
        except FileNotFoundError:
            bot.send_message(
                chat_id=callback.message.chat.id,
                text="Error!"
            )
    elif callback.data == 'AutomatedandInformationSystemsf':
        # Создаём клавиатуру с кнопкой (пример)
        markupf39 = types.InlineKeyboardMarkup()
       # button = types.InlineKeyboardButton("Назад", callback_data='back')
        #markup7.add(button)

        # Путь к фото (относительно папки запуска скрипта)
        photo_path = ""
        try:
            with open(photo_path, 'rb') as f:
                bot.send_photo(
                    chat_id=callback.message.chat.id,
                    photo=f,
                    reply_markup=markupf39
                )
        except FileNotFoundError:
            bot.send_message(
                chat_id=callback.message.chat.id,
                text="Error!"
            )
    elif callback.data == 'PowerEngineeringf':
        # Создаём клавиатуру с кнопкой (пример)
        markupf40 = types.InlineKeyboardMarkup()
       # button = types.InlineKeyboardButton("Назад", callback_data='back')
        #markup7.add(button)

        # Путь к фото (относительно папки запуска скрипта)
        photo_path = ""
        try:
            with open(photo_path, 'rb') as f:
                bot.send_photo(
                    chat_id=callback.message.chat.id,
                    photo=f,
                    reply_markup=markupf40
                )
        except FileNotFoundError:
            bot.send_message(
                chat_id=callback.message.chat.id,
                text="Error!"
            )


bot.polling(none_stop=True)

