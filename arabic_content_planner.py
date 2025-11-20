#!/usr/bin/env python3
"""
Arabic Content Planner for GTM & Clay Videos
Generates comprehensive content plan for YouTube, Facebook, LinkedIn, and Instagram
"""

import json
from datetime import datetime, timedelta
from typing import List, Dict
import random


class ArabicContentPlanner:
    """Generate Arabic content plan based on video analysis"""

    def __init__(self, transcripts_file='transcripts_output.json', analysis_file='content_analysis.json'):
        self.transcripts = []
        self.analysis = {}

        # Load data
        try:
            with open(transcripts_file, 'r', encoding='utf-8') as f:
                self.transcripts = json.load(f)
        except FileNotFoundError:
            print(f"⚠️  {transcripts_file} not found")

        try:
            with open(analysis_file, 'r', encoding='utf-8') as f:
                self.analysis = json.load(f)
        except FileNotFoundError:
            print(f"⚠️  {analysis_file} not found")

    def categorize_videos(self) -> Dict[str, List[Dict]]:
        """Categorize videos by topic"""
        categories = {
            'Clay_Basics': [],
            'Clay_Advanced': [],
            'GTM_Engineering': [],
            'Cold_Email': [],
            'LinkedIn_Automation': [],
            'Web_Scraping': [],
            'Lead_Generation': [],
            'Recruitment': [],
            'Integration_Tools': [],
            'Sales_Scripts': []
        }

        for video in self.transcripts:
            if not video.get('success'):
                continue

            title = video.get('Title', '').lower()
            transcript = (video.get('transcript') or '').lower()

            # Categorize based on title and transcript
            if 'beginner' in title or 'tutorial' in title or 'course' in title or 'master' in title:
                categories['Clay_Basics'].append(video)

            if 'gtm' in title or 'go to market' in title or 'engineer' in title:
                categories['GTM_Engineering'].append(video)

            if 'cold email' in title or 'email' in title or 'smartlead' in title:
                categories['Cold_Email'].append(video)

            if 'linkedin' in title or 'sales navigator' in title or 'heyreach' in title:
                categories['LinkedIn_Automation'].append(video)

            if 'scrape' in title or 'scraping' in title:
                categories['Web_Scraping'].append(video)

            if 'lead' in title or 'find' in title or 'search' in title:
                categories['Lead_Generation'].append(video)

            if 'recruit' in title or 'hiring' in title or 'candidate' in title:
                categories['Recruitment'].append(video)

            if any(tool in title for tool in ['apify', 'phantom', 'zenrows', 'instantly', 'lemlist']):
                categories['Integration_Tools'].append(video)

            if 'sales script' in title or 'pitch' in title or 'close' in title:
                categories['Sales_Scripts'].append(video)

            if 'formula' in title or 'waterfall' in title or 'enrichment' in title:
                categories['Clay_Advanced'].append(video)

        return categories

    def generate_youtube_content_plan(self, categories: Dict) -> List[Dict]:
        """Generate YouTube video content plan in Arabic"""
        youtube_plan = []

        # Video ideas based on analyzed content
        video_ideas = [
            {
                'title_ar': 'دليل Clay.com الشامل للمبتدئين - تعلم GTM Engineering من الصفر',
                'title_en': 'Complete Clay.com Guide for Beginners - Learn GTM Engineering from Zero',
                'category': 'Clay_Basics',
                'duration': '20-30 دقيقة',
                'description_ar': 'شرح شامل لأساسيات Clay.com وكيفية استخدامه في هندسة التسويق',
                'key_topics': ['مقدمة عن Clay', 'إنشاء أول جدول', 'استخدام Enrichments', 'الربط مع الأدوات']
            },
            {
                'title_ar': 'كيف تصبح GTM Engineer محترف في 2025',
                'title_en': 'How to Become a Professional GTM Engineer in 2025',
                'category': 'GTM_Engineering',
                'duration': '15-20 دقيقة',
                'description_ar': 'خارطة طريق كاملة للعمل كمهندس تسويق ذهاب للسوق',
                'key_topics': ['ما هو GTM Engineer', 'المهارات المطلوبة', 'الأدوات الأساسية', 'كيف تبدأ']
            },
            {
                'title_ar': 'أتمتة البريد الإلكتروني الباردة باستخدام Clay + Smartlead',
                'title_en': 'Automate Cold Email with Clay + Smartlead',
                'category': 'Cold_Email',
                'duration': '12-15 دقيقة',
                'description_ar': 'طريقة عملية لأتمتة حملات البريد الإلكتروني من البداية للنهاية',
                'key_topics': ['إعداد Clay', 'ربط Smartlead', 'كتابة رسائل مخصصة', 'تتبع النتائج']
            },
            {
                'title_ar': 'استخراج بيانات LinkedIn باستخدام Clay - مجاناً',
                'title_en': 'Extract LinkedIn Data Using Clay - Free',
                'category': 'Web_Scraping',
                'duration': '10-12 دقيقة',
                'description_ar': 'تعلم كيفية استخراج بيانات الشركات والموظفين من LinkedIn',
                'key_topics': ['Sales Navigator', 'استخراج البيانات', 'تنظيف البيانات', 'تصدير القوائم']
            },
            {
                'title_ar': 'بناء نظام Lead Generation كامل بـ Clay.com',
                'title_en': 'Build Complete Lead Generation System with Clay.com',
                'category': 'Lead_Generation',
                'duration': '18-25 دقيقة',
                'description_ar': 'نظام متكامل لتوليد العملاء المحتملين تلقائياً',
                'key_topics': ['العثور على الشركات', 'العثور على الأشخاص', 'التحقق من البريد', 'الإرسال التلقائي']
            },
            {
                'title_ar': '10 حيل في Clay توفر عليك 700$ شهرياً',
                'title_en': '10 Clay Hacks That Save You $700/Month',
                'category': 'Clay_Advanced',
                'duration': '8-10 دقيقة',
                'description_ar': 'طرق ذكية لتوفير التكاليف داخل Clay.com',
                'key_topics': ['استخدام APIs مجانية', 'تحسين Waterfalls', 'بدائل رخيصة', 'إدارة Credits']
            },
            {
                'title_ar': 'كيف تجد أول عميل لخدمات Clay.com',
                'title_en': 'How to Find Your First Clay.com Client',
                'category': 'GTM_Engineering',
                'duration': '12-15 دقيقة',
                'description_ar': 'استراتيجية عملية للحصول على عملاء لخدمات GTM',
                'key_topics': ['تحديد السوق المستهدف', 'بناء Portfolio', 'التسعير', 'التواصل مع العملاء']
            },
            {
                'title_ar': 'أتمتة LinkedIn الصحيحة - HeyReach + Clay',
                'title_en': 'Proper LinkedIn Automation - HeyReach + Clay',
                'category': 'LinkedIn_Automation',
                'duration': '14-16 دقيقة',
                'description_ar': 'كيف تؤتمت رسائل LinkedIn بشكل آمن وفعال',
                'key_topics': ['إعداد HeyReach', 'ربطه مع Clay', 'كتابة الرسائل', 'تجنب الحظر']
            },
            {
                'title_ar': 'استخراج بيانات Google Maps لأي مدينة - مجاناً',
                'title_en': 'Scrape Google Maps Data for Any City - Free',
                'category': 'Web_Scraping',
                'duration': '8-10 دقيقة',
                'description_ar': 'طريقة سهلة لاستخراج بيانات الشركات المحلية',
                'key_topics': ['استخدام Outscraper', 'تصفية النتائج', 'الحصول على معلومات الاتصال', 'التصدير إلى Clay']
            },
            {
                'title_ar': 'سكريبت المبيعات الذي أغلق صفقات بـ 500,000$',
                'title_en': 'The Sales Script That Closed $500,000 Deals',
                'category': 'Sales_Scripts',
                'duration': '15-20 دقيقة',
                'description_ar': 'سكريبت مبيعات مجرب وناجح للمكالمات',
                'key_topics': ['فتح المكالمة', 'اكتشاف الألم', 'تقديم الحل', 'الإغلاق']
            },
            {
                'title_ar': 'Clay للمبتدئين - 17 دقيقة فقط',
                'title_en': 'Clay for Beginners - Just 17 Minutes',
                'category': 'Clay_Basics',
                'duration': '17 دقيقة',
                'description_ar': 'دليل سريع ومختصر لفهم Clay.com',
                'key_topics': ['واجهة Clay', 'Columns & Rows', 'Enrichments', 'أول مشروع']
            },
            {
                'title_ar': 'بناء Email Waterfall احترافي في Clay',
                'title_en': 'Build Professional Email Waterfall in Clay',
                'category': 'Clay_Advanced',
                'duration': '10-12 دقيقة',
                'description_ar': 'كيف تجد البريد الإلكتروني بأقل تكلفة ممكنة',
                'key_topics': ['ما هو Waterfall', 'ترتيب الأدوات', 'توفير Credits', 'أفضل الممارسات']
            }
        ]

        # Add more ideas based on categories
        for idx, idea in enumerate(video_ideas, 1):
            youtube_plan.append({
                'video_number': idx,
                **idea,
                'thumbnail_ideas': self._generate_thumbnail_ideas(idea['title_ar']),
                'tags': self._generate_tags(idea['category']),
                'target_audience': self._get_target_audience(idea['category'])
            })

        return youtube_plan

    def generate_social_media_plan(self, categories: Dict) -> Dict:
        """Generate social media content plan"""
        plan = {
            'linkedin': self._generate_linkedin_plan(categories),
            'facebook': self._generate_facebook_plan(categories),
            'instagram_reels': self._generate_instagram_plan(categories)
        }
        return plan

    def _generate_linkedin_plan(self, categories: Dict) -> List[Dict]:
        """Generate LinkedIn content ideas"""
        linkedin_posts = [
            {
                'post_number': 1,
                'type': 'Carousel',
                'title_ar': '5 أخطاء تقتل حملات البريد الإلكتروني الباردة',
                'title_en': '5 Mistakes That Kill Cold Email Campaigns',
                'slides': 6,
                'description_ar': 'كاروسيل تعليمي عن أهم الأخطاء في Cold Email',
                'cta': 'تابعني لمزيد من نصائح GTM Engineering'
            },
            {
                'post_number': 2,
                'type': 'Text Post',
                'title_ar': 'كيف بنيت نظام Lead Generation يجلب 50 عميل محتمل يومياً',
                'title_en': 'How I Built a Lead Gen System That Gets 50 Leads Daily',
                'description_ar': 'قصة نجاح + خطوات عملية',
                'cta': 'علق "نعم" وسأرسل لك الدليل الكامل'
            },
            {
                'post_number': 3,
                'type': 'Carousel',
                'title_ar': 'دليل Clay.com للمبتدئين - 10 شرائح',
                'title_en': 'Clay.com Guide for Beginners - 10 Slides',
                'slides': 10,
                'description_ar': 'شرح مبسط لأساسيات Clay',
                'cta': 'احفظ هذا المنشور للرجوع إليه لاحقاً'
            },
            {
                'post_number': 4,
                'type': 'Video',
                'title_ar': 'شاهد كيف أجد 100 إيميل في 5 دقائق باستخدام Clay',
                'title_en': 'Watch How I Find 100 Emails in 5 Minutes Using Clay',
                'duration': '60-90 ثانية',
                'description_ar': 'فيديو قصير يشرح العملية',
                'cta': 'شارك هذا مع فريق المبيعات'
            },
            {
                'post_number': 5,
                'type': 'Text Post',
                'title_ar': 'لماذا فشل 90% من مشاريع GTM؟ (والحل)',
                'title_en': 'Why 90% of GTM Projects Fail? (And The Solution)',
                'description_ar': 'تحليل للأخطاء الشائعة',
                'cta': 'ما رأيك؟ شاركني في التعليقات'
            },
            {
                'post_number': 6,
                'type': 'Carousel',
                'title_ar': '7 أدوات لا غنى عنها لكل GTM Engineer',
                'title_en': '7 Essential Tools for Every GTM Engineer',
                'slides': 8,
                'description_ar': 'قائمة الأدوات الضرورية مع الشرح',
                'cta': 'أي أداة تستخدم أنت؟'
            },
            {
                'post_number': 7,
                'type': 'Poll',
                'title_ar': 'ما أكبر تحدي تواجهه في Lead Generation؟',
                'title_en': 'What\'s Your Biggest Challenge in Lead Generation?',
                'options': ['العثور على Leads', 'التحقق من الإيميلات', 'كتابة الرسائل', 'التتبع والقياس'],
                'description_ar': 'استطلاع رأي للتفاعل',
                'cta': 'صوت وشاركنا تجربتك'
            },
            {
                'post_number': 8,
                'type': 'Case Study',
                'title_ar': 'كيف ساعدت شركة على زيادة Leads بنسبة 300%',
                'title_en': 'How I Helped a Company Increase Leads by 300%',
                'description_ar': 'دراسة حالة مفصلة',
                'cta': 'هل تحتاج نفس النتائج؟ راسلني'
            },
            {
                'post_number': 9,
                'type': 'Carousel',
                'title_ar': 'خطة 30 يوم لتعلم GTM Engineering',
                'title_en': '30-Day Plan to Learn GTM Engineering',
                'slides': 12,
                'description_ar': 'خطة تعليمية مفصلة',
                'cta': 'احفظ وابدأ اليوم'
            },
            {
                'post_number': 10,
                'type': 'Text Post',
                'title_ar': 'الفرق بين GTM Engineer و Sales Operations',
                'title_en': 'The Difference Between GTM Engineer and Sales Ops',
                'description_ar': 'توضيح للفروقات',
                'cta': 'شارك رأيك'
            }
        ]

        return linkedin_posts

    def _generate_facebook_plan(self, categories: Dict) -> List[Dict]:
        """Generate Facebook content ideas"""
        facebook_posts = [
            {
                'post_number': 1,
                'type': 'Video',
                'title_ar': 'تعلم Clay.com في 5 دقائق - للمبتدئين',
                'title_en': 'Learn Clay.com in 5 Minutes - For Beginners',
                'description_ar': 'فيديو تعليمي سريع',
                'best_time': 'الثلاثاء والخميس 8-10 صباحاً'
            },
            {
                'post_number': 2,
                'type': 'Infographic',
                'title_ar': 'مقارنة بين أفضل أدوات GTM Engineering',
                'title_en': 'Comparison of Best GTM Engineering Tools',
                'description_ar': 'إنفوجرافيك مقارن',
                'best_time': 'الأحد والأربعاء 12-2 ظهراً'
            },
            {
                'post_number': 3,
                'type': 'Live Session',
                'title_ar': 'بث مباشر: اسألني أي شيء عن Clay و GTM',
                'title_en': 'Live: Ask Me Anything About Clay & GTM',
                'description_ar': 'جلسة أسئلة وأجوبة حية',
                'best_time': 'الجمعة 6-7 مساءً'
            },
            {
                'post_number': 4,
                'type': 'Tutorial',
                'title_ar': 'كيف تبني أول حملة Lead Generation',
                'title_en': 'How to Build Your First Lead Gen Campaign',
                'description_ar': 'شرح خطوة بخطوة',
                'best_time': 'الثلاثاء 10-12 صباحاً'
            },
            {
                'post_number': 5,
                'type': 'Success Story',
                'title_ar': 'قصة نجاح: من صفر إلى 100 عميل في شهر',
                'title_en': 'Success Story: From 0 to 100 Clients in One Month',
                'description_ar': 'قصة ملهمة مع خطوات عملية',
                'best_time': 'الأحد 1-3 ظهراً'
            }
        ]

        return facebook_posts

    def _generate_instagram_plan(self, categories: Dict) -> List[Dict]:
        """Generate Instagram Reels ideas"""
        reels = [
            {
                'reel_number': 1,
                'duration': '15-30 ثانية',
                'title_ar': 'هذه الأداة ستغير طريقة عملك - Clay.com',
                'title_en': 'This Tool Will Change How You Work - Clay.com',
                'hook': 'توقف عن العمل اليدوي!',
                'script_ar': '1. المشكلة\n2. الحل (Clay)\n3. النتيجة',
                'music_style': 'موسيقى حماسية',
                'hashtags': '#GTM #Clay #Automation #LeadGen #Arabic'
            },
            {
                'reel_number': 2,
                'duration': '30-45 ثانية',
                'title_ar': 'كيف تجد 100 إيميل في دقيقتين',
                'title_en': 'How to Find 100 Emails in 2 Minutes',
                'hook': 'هل تبحث عن عملاء؟',
                'script_ar': '1. افتح Clay\n2. أضف الشركات\n3. شغل Enrichment\n4. احصل على النتائج',
                'music_style': 'موسيقى سريعة',
                'hashtags': '#LeadGeneration #Sales #B2B #Tips'
            },
            {
                'reel_number': 3,
                'duration': '20-30 ثانية',
                'title_ar': '5 أخطاء في البريد الإلكتروني الباردة',
                'title_en': '5 Mistakes in Cold Email',
                'hook': 'هل رسائلك لا تحصل على رد؟',
                'script_ar': 'عرض سريع للأخطاء الخمسة',
                'music_style': 'موسيقى تشويقية',
                'hashtags': '#ColdEmail #EmailMarketing #Sales'
            },
            {
                'reel_number': 4,
                'duration': '45-60 ثانية',
                'title_ar': 'طريقتي لإيجاد عملاء على LinkedIn',
                'title_en': 'My Method to Find Clients on LinkedIn',
                'hook': 'هذه الطريقة جلبت لي 50 عميل',
                'script_ar': 'شرح الطريقة مع Screen Recording',
                'music_style': 'موسيقى هادئة احترافية',
                'hashtags': '#LinkedIn #B2B #Networking'
            },
            {
                'reel_number': 5,
                'duration': '30 ثانية',
                'title_ar': 'هل تعرف ما هو GTM Engineer؟',
                'title_en': 'Do You Know What a GTM Engineer Is?',
                'hook': 'الوظيفة الأعلى طلباً في 2025',
                'script_ar': 'تعريف + مهارات + رواتب',
                'music_style': 'موسيقى حماسية',
                'hashtags': '#GTMEngineer #CareerTips #Tech'
            },
            {
                'reel_number': 6,
                'duration': '25-35 ثانية',
                'title_ar': 'أتمتة كل شيء باستخدام هذه الأدوات',
                'title_en': 'Automate Everything with These Tools',
                'hook': 'وفر 10 ساعات أسبوعياً',
                'script_ar': 'عرض سريع للأدوات (Clay, Smartlead, HeyReach)',
                'music_style': 'موسيقى إلكترونية',
                'hashtags': '#Automation #Productivity #Tools'
            },
            {
                'reel_number': 7,
                'duration': '40-50 ثانية',
                'title_ar': 'من صفر إلى GTM Engineer في 30 يوم',
                'title_en': 'From Zero to GTM Engineer in 30 Days',
                'hook': 'يمكنك البدء اليوم!',
                'script_ar': 'خطة الـ 30 يوم مختصرة',
                'music_style': 'موسيقى ملهمة',
                'hashtags': '#Learning #GTM #Career'
            },
            {
                'reel_number': 8,
                'duration': '20-30 ثانية',
                'title_ar': 'هذا الخطأ يكلفك آلاف الدولارات',
                'title_en': 'This Mistake Costs You Thousands',
                'hook': 'معظم الناس يفعلون هذا!',
                'script_ar': 'شرح الخطأ + الحل السريع',
                'music_style': 'موسيقى تشويقية',
                'hashtags': '#Business #Money #Tips'
            },
            {
                'reel_number': 9,
                'duration': '35-45 ثانية',
                'title_ar': 'يوم في حياة GTM Engineer',
                'title_en': 'Day in the Life of a GTM Engineer',
                'hook': 'تعال معي في يومي',
                'script_ar': 'عرض المهام اليومية بشكل سريع',
                'music_style': 'موسيقى vlog',
                'hashtags': '#DayInMyLife #GTM #Work'
            },
            {
                'reel_number': 10,
                'duration': '30-40 ثانية',
                'title_ar': 'كيف تحصل على أول عميل بـ Clay',
                'title_en': 'How to Get Your First Client with Clay',
                'hook': 'الطريقة التي نجحت معي',
                'script_ar': '1. تعلم الأساسيات\n2. ابني Portfolio\n3. تواصل\n4. أغلق الصفقة',
                'music_style': 'موسيقى نجاح',
                'hashtags': '#Freelancing #FirstClient #Success'
            }
        ]

        return reels

    def _generate_thumbnail_ideas(self, title: str) -> List[str]:
        """Generate thumbnail ideas for YouTube videos"""
        return [
            'خلفية ملونة + نص كبير بالعربية',
            'صورة شخصية + عناصر جرافيك',
            'Screenshot من Clay + سهم توضيحي',
            'أرقام كبيرة + نتائج واضحة'
        ]

    def _generate_tags(self, category: str) -> List[str]:
        """Generate relevant tags"""
        base_tags = ['GTM', 'Clay', 'بالعربي', 'تعليم', 'Tutorial']

        category_tags = {
            'Clay_Basics': ['Clay Tutorial', 'مبتدئين', 'Basics'],
            'GTM_Engineering': ['GTM Engineer', 'Go To Market', 'هندسة التسويق'],
            'Cold_Email': ['Cold Email', 'بريد بارد', 'Email Marketing'],
            'LinkedIn_Automation': ['LinkedIn', 'لينكد إن', 'Automation'],
            'Web_Scraping': ['Web Scraping', 'استخراج بيانات', 'Data'],
            'Lead_Generation': ['Lead Generation', 'عملاء محتملين', 'Leads'],
            'Recruitment': ['Recruitment', 'توظيف', 'HR'],
            'Integration_Tools': ['Tools', 'أدوات', 'Integration'],
            'Sales_Scripts': ['Sales', 'مبيعات', 'Script']
        }

        return base_tags + category_tags.get(category, [])

    def _get_target_audience(self, category: str) -> str:
        """Get target audience for category"""
        audiences = {
            'Clay_Basics': 'المبتدئين في Clay والراغبين في تعلم GTM',
            'GTM_Engineering': 'المهتمين بالعمل كـ GTM Engineer',
            'Cold_Email': 'فرق المبيعات والتسويق',
            'LinkedIn_Automation': 'مسوقي B2B ومديري المبيعات',
            'Web_Scraping': 'محللي البيانات ومطوري الأعمال',
            'Lead_Generation': 'رواد الأعمال وفرق النمو',
            'Recruitment': 'مسؤولي التوظيف والـ HR',
            'Integration_Tools': 'المستخدمين المتقدمين لـ Clay',
            'Sales_Scripts': 'فرق المبيعات ومديري الحسابات'
        }
        return audiences.get(category, 'الجمهور العام المهتم بـ GTM')

    def generate_posting_schedule(self, weeks: int = 12) -> List[Dict]:
        """Generate posting schedule for all platforms"""
        schedule = []
        start_date = datetime.now()

        # YouTube: 2 videos per week
        # LinkedIn: 3 posts per week
        # Facebook: 2 posts per week
        # Instagram Reels: 4 reels per week

        for week in range(weeks):
            week_start = start_date + timedelta(weeks=week)

            week_schedule = {
                'week': week + 1,
                'start_date': week_start.strftime('%Y-%m-%d'),
                'youtube': [],
                'linkedin': [],
                'facebook': [],
                'instagram': []
            }

            # YouTube (Sunday & Wednesday)
            week_schedule['youtube'].append({
                'day': 'الأحد',
                'date': (week_start).strftime('%Y-%m-%d'),
                'time': '5:00 مساءً'
            })
            week_schedule['youtube'].append({
                'day': 'الأربعاء',
                'date': (week_start + timedelta(days=3)).strftime('%Y-%m-%d'),
                'time': '5:00 مساءً'
            })

            # LinkedIn (Monday, Wednesday, Friday)
            week_schedule['linkedin'].append({
                'day': 'الإثنين',
                'date': (week_start + timedelta(days=1)).strftime('%Y-%m-%d'),
                'time': '9:00 صباحاً'
            })
            week_schedule['linkedin'].append({
                'day': 'الأربعاء',
                'date': (week_start + timedelta(days=3)).strftime('%Y-%m-%d'),
                'time': '9:00 صباحاً'
            })
            week_schedule['linkedin'].append({
                'day': 'الجمعة',
                'date': (week_start + timedelta(days=5)).strftime('%Y-%m-%d'),
                'time': '9:00 صباحاً'
            })

            # Facebook (Tuesday, Thursday)
            week_schedule['facebook'].append({
                'day': 'الثلاثاء',
                'date': (week_start + timedelta(days=2)).strftime('%Y-%m-%d'),
                'time': '10:00 صباحاً'
            })
            week_schedule['facebook'].append({
                'day': 'الخميس',
                'date': (week_start + timedelta(days=4)).strftime('%Y-%m-%d'),
                'time': '10:00 صباحاً'
            })

            # Instagram Reels (Monday, Tuesday, Thursday, Saturday)
            week_schedule['instagram'].append({
                'day': 'الإثنين',
                'date': (week_start + timedelta(days=1)).strftime('%Y-%m-%d'),
                'time': '7:00 مساءً'
            })
            week_schedule['instagram'].append({
                'day': 'الثلاثاء',
                'date': (week_start + timedelta(days=2)).strftime('%Y-%m-%d'),
                'time': '7:00 مساءً'
            })
            week_schedule['instagram'].append({
                'day': 'الخميس',
                'date': (week_start + timedelta(days=4)).strftime('%Y-%m-%d'),
                'time': '7:00 مساءً'
            })
            week_schedule['instagram'].append({
                'day': 'السبت',
                'date': (week_start + timedelta(days=6)).strftime('%Y-%m-%d'),
                'time': '7:00 مساءً'
            })

            schedule.append(week_schedule)

        return schedule

    def create_comprehensive_plan(self) -> Dict:
        """Create comprehensive content plan"""
        categories = self.categorize_videos()

        plan = {
            'overview': {
                'total_videos_analyzed': len(self.transcripts),
                'successful_transcripts': sum(1 for v in self.transcripts if v.get('success')),
                'plan_duration': '12 أسابيع (3 أشهر)',
                'target_audience': 'المهتمين بتعلم GTM Engineering و Clay في العالم العربي',
                'main_focus': 'تقديم محتوى تعليمي عملي بالعربية عن Clay و GTM Engineering'
            },
            'content_pillars': [
                'أساسيات Clay.com',
                'GTM Engineering',
                'Lead Generation',
                'Cold Email & Automation',
                'LinkedIn Automation',
                'Web Scraping & Data',
                'قصص نجاح وحالات عملية'
            ],
            'youtube_plan': self.generate_youtube_content_plan(categories),
            'social_media': self.generate_social_media_plan(categories),
            'posting_schedule': self.generate_posting_schedule(12),
            'success_metrics': {
                'youtube': {
                    'target_subscribers': '1,000 مشترك في 3 أشهر',
                    'target_views': '10,000 مشاهدة شهرياً',
                    'target_watch_time': '4,000 ساعة في السنة'
                },
                'linkedin': {
                    'target_followers': '2,000 متابع في 3 أشهر',
                    'target_engagement': '5% معدل تفاعل',
                    'target_leads': '20-30 استفسار شهرياً'
                },
                'facebook': {
                    'target_followers': '1,500 متابع',
                    'target_reach': '5,000 وصول شهري'
                },
                'instagram': {
                    'target_followers': '3,000 متابع',
                    'target_views': '50,000 مشاهدة ريلز شهرياً'
                }
            },
            'recommended_tools': {
                'video_editing': ['DaVinci Resolve', 'CapCut', 'Adobe Premiere'],
                'graphic_design': ['Canva Pro', 'Figma', 'Adobe Photoshop'],
                'scheduling': ['Buffer', 'Later', 'Hootsuite'],
                'analytics': ['YouTube Studio', 'LinkedIn Analytics', 'Meta Business Suite'],
                'transcription': ['Otter.ai', 'Descript']
            }
        }

        return plan

    def save_plan(self, plan: Dict, filename: str = 'arabic_media_plan.json'):
        """Save the plan to a JSON file"""
        with open(filename, 'w', encoding='utf-8') as f:
            json.dump(plan, f, indent=2, ensure_ascii=False)
        print(f"\n✅ خطة المحتوى محفوظة في: {filename}")

    def create_readable_report(self, plan: Dict, filename: str = 'media_plan_report.txt'):
        """Create a readable text report in Arabic"""
        report = f"""
{'='*80}
خطة المحتوى الشاملة - GTM Engineering & Clay بالعربية
{'='*80}

📊 نظرة عامة:
   إجمالي الفيديوهات المحللة: {plan['overview']['total_videos_analyzed']}
   الترانسكريبت الناجحة: {plan['overview']['successful_transcripts']}
   مدة الخطة: {plan['overview']['plan_duration']}
   الجمهور المستهدف: {plan['overview']['target_audience']}

{'='*80}
🎯 أعمدة المحتوى الرئيسية:
{'='*80}
"""

        for idx, pillar in enumerate(plan['content_pillars'], 1):
            report += f"   {idx}. {pillar}\n"

        report += f"\n{'='*80}\n📺 خطة محتوى يوتيوب ({len(plan['youtube_plan'])} فيديو):\n{'='*80}\n\n"

        for video in plan['youtube_plan'][:10]:  # First 10 videos
            report += f"""
فيديو #{video['video_number']}: {video['title_ar']}
   English: {video['title_en']}
   المدة المقترحة: {video['duration']}
   الفئة: {video['category']}
   الجمهور المستهدف: {video['target_audience']}
   الوصف: {video['description_ar']}
   المواضيع الرئيسية: {', '.join(video['key_topics'])}
   الهاشتاقات: {', '.join(video['tags'][:5])}
{'-'*80}
"""

        report += f"\n{'='*80}\n💼 خطة محتوى LinkedIn ({len(plan['social_media']['linkedin'])} منشور):\n{'='*80}\n\n"

        for post in plan['social_media']['linkedin'][:5]:
            report += f"""
منشور #{post['post_number']}: {post['title_ar']}
   النوع: {post['type']}
   الوصف: {post['description_ar']}
   CTA: {post['cta']}
{'-'*80}
"""

        report += f"\n{'='*80}\n📘 خطة محتوى Facebook ({len(plan['social_media']['facebook'])} منشور):\n{'='*80}\n\n"

        for post in plan['social_media']['facebook']:
            report += f"""
منشور #{post['post_number']}: {post['title_ar']}
   النوع: {post['type']}
   الوصف: {post['description_ar']}
   أفضل وقت للنشر: {post['best_time']}
{'-'*80}
"""

        report += f"\n{'='*80}\n📱 خطة محتوى Instagram Reels ({len(plan['social_media']['instagram_reels'])} ريل):\n{'='*80}\n\n"

        for reel in plan['social_media']['instagram_reels'][:5]:
            report += f"""
ريل #{reel['reel_number']}: {reel['title_ar']}
   المدة: {reel['duration']}
   Hook: {reel['hook']}
   السكريبت: {reel['script_ar']}
   نوع الموسيقى: {reel['music_style']}
   الهاشتاقات: {reel['hashtags']}
{'-'*80}
"""

        report += f"\n{'='*80}\n📅 جدول النشر (أول 4 أسابيع):\n{'='*80}\n\n"

        for week in plan['posting_schedule'][:4]:
            report += f"""
الأسبوع {week['week']} - يبدأ: {week['start_date']}
   YouTube: {len(week['youtube'])} فيديو
   LinkedIn: {len(week['linkedin'])} منشور
   Facebook: {len(week['facebook'])} منشور
   Instagram: {len(week['instagram'])} ريل
{'-'*80}
"""

        report += f"\n{'='*80}\n🎯 مقاييس النجاح المستهدفة:\n{'='*80}\n\n"

        report += f"""
YouTube:
   المشتركون: {plan['success_metrics']['youtube']['target_subscribers']}
   المشاهدات: {plan['success_metrics']['youtube']['target_views']}
   وقت المشاهدة: {plan['success_metrics']['youtube']['target_watch_time']}

LinkedIn:
   المتابعون: {plan['success_metrics']['linkedin']['target_followers']}
   معدل التفاعل: {plan['success_metrics']['linkedin']['target_engagement']}
   الاستفسارات: {plan['success_metrics']['linkedin']['target_leads']}

Facebook:
   المتابعون: {plan['success_metrics']['facebook']['target_followers']}
   الوصول الشهري: {plan['success_metrics']['facebook']['target_reach']}

Instagram:
   المتابعون: {plan['success_metrics']['instagram']['target_followers']}
   مشاهدات الريلز: {plan['success_metrics']['instagram']['target_views']}
"""

        report += f"\n{'='*80}\n🛠️ الأدوات الموصى بها:\n{'='*80}\n\n"

        for category, tools in plan['recommended_tools'].items():
            report += f"   {category}: {', '.join(tools)}\n"

        report += f"\n{'='*80}\n"

        with open(filename, 'w', encoding='utf-8') as f:
            f.write(report)

        print(f"✅ التقرير المفصل محفوظ في: {filename}")

        return report


def main():
    """Main execution"""
    print("""
    ╔══════════════════════════════════════════════════════════╗
    ║     Arabic Content Planner for GTM & Clay Videos        ║
    ║        خطة محتوى شاملة بالعربية                         ║
    ╚══════════════════════════════════════════════════════════╝
    """)

    planner = ArabicContentPlanner()

    print("\n📊 جاري إنشاء خطة المحتوى...")

    comprehensive_plan = planner.create_comprehensive_plan()

    print("\n💾 جاري حفظ الملفات...")

    planner.save_plan(comprehensive_plan, 'arabic_media_plan.json')
    report = planner.create_readable_report(comprehensive_plan, 'media_plan_report.txt')

    print("\n" + "="*60)
    print("✅ تم إنشاء خطة المحتوى بنجاح!")
    print("="*60)
    print("\nالملفات المحفوظة:")
    print("   1. arabic_media_plan.json - الخطة الكاملة بصيغة JSON")
    print("   2. media_plan_report.txt - التقرير المفصل بالعربية")
    print("\n📈 ملخص الخطة:")
    print(f"   • {len(comprehensive_plan['youtube_plan'])} فيديو يوتيوب")
    print(f"   • {len(comprehensive_plan['social_media']['linkedin'])} منشور LinkedIn")
    print(f"   • {len(comprehensive_plan['social_media']['facebook'])} منشور Facebook")
    print(f"   • {len(comprehensive_plan['social_media']['instagram_reels'])} ريل Instagram")
    print(f"   • جدول نشر لمدة 12 أسبوع")
    print("\n🎯 الخطوة التالية:")
    print("   راجع الملفات واختر المحتوى المناسب للبدء!")
    print("="*60 + "\n")


if __name__ == "__main__":
    main()
