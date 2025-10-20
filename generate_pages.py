#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
UAE Car Services Website Generator
Generates 2000+ pages with SEO optimization for car services in UAE
"""

import os
import json
from datetime import datetime

# Base directory
BASE_DIR = r"c:\Users\HP\omar55"

# UAE Emirates and their major areas
EMIRATES_DATA = {
    "dubai": {
        "name": "دبي",
        "name_en": "Dubai", 
        "areas": [
            "مدينة دبي", "ديرة", "بر دبي", "جميرا", "المرينا", "وسط دبي",
            "دبي مول", "برج خليفة", "جميرا بيتش", "النخلة جميرا", "مدينة دبي للإنترنت",
            "مدينة دبي للإعلام", "الخليج التجاري", "دبي فيستيفال سيتي", "موتور سيتي",
            "دبي لاند", "الورسان", "دبي إنفستمنت بارك", "جرين كوميونيتي", "الينابيع",
            "البحيرات", "نخلة جبل علي", "العبار", "الصفا", "أم الشيف", "الخوانيج",
            "ند الشبا", "الراشدية", "الوصل", "التلة", "الكرامة", "المنخول",
            "الرفاع", "الجداف", "نايف", "الريگا", "القوز", "العوير", "ورسان",
            "دبي ساوث", "ميدان", "أكاديميا", "عقارات جميرا", "موبار فيلاز", "تاون سكوير",
            "دامك هيلز", "عربيلا", "فيلا نوفا", "لا ريفا", "مردف", "ند الحمر"
        ]
    },
    "abu-dhabi": {
        "name": "أبوظبي",
        "name_en": "Abu Dhabi",
        "areas": [
            "مدينة أبوظبي", "العين", "الظفرة", "جزيرة ياس", "مصفح", "الخالدية",
            "الكورنيش", "مدينة زايد", "شاطئ الراحة", "السعديات", "الرها", "شعبية مصفح",
            "المطار", "المرور", "الحدائق", "الزعفرانة", "النهدة", "مدينة محمد بن زايد",
            "الشوامخ", "شعبية الكلم", "العليا", "الشهامة", "الرحبة", "مدينة خليفة",
            "البطين", "أبو ظبي مولز", "الوثبة", "العريان", "كاسر الأمواج", "رم",
            "ليوا", "مرحبا", "السلع", "غياثي", "المرفأ", "الجرف", "ماكان",
            "العاصمة", "الكرامة أبوظبي", "الخبيسي", "عدن", "مدينة زايد الرياضية",
            "القرم", "الطريف", "دانة", "مدينة الأنوار", "بوابة أبوظبي", "البان"
        ]
    },
    "sharjah": {
        "name": "الشارقة",
        "name_en": "Sharjah", 
        "areas": [
            "مدينة الشارقة", "خورفكان", "كلباء", "دبا الحصن", "الحمرية", "مليحة",
            "النهدة الشارقة", "الخان", "الرمرام", "السيوح", "الطي", "الحليو",
            "الجزات", "الخزامى", "الشارقة الجديدة", "الشامخة", "الدراري", "الجرينة",
            "حلوان", "المجاز", "خورفكان", "النباهة", "القرائن", "الناصرية",
            "المريجة", "عزرا", "الشوامخ الشارقة", "البحيرة", "الفشت", "الحمداية",
            "العزرا", "الدار البيضاء", "المنطقة الصناعية", "مدينة الشارقة للخدمات الإنسانية",
            "الخليج", "صناعية الشارقة", "المويهات", "الراشدة", "النوف", "الصداقة",
            "السور", "الثقافة", "كورنيش عجمان", "الرحمانية", "النعيمية", "الواجهة البحرية"
        ]
    },
    "ajman": {
        "name": "عجمان", 
        "name_en": "Ajman",
        "areas": [
            "مدينة عجمان", "النعيمية", "الراشدية عجمان", "الحميدية", "الجرف",
            "الكورنيش عجمان", "الحطة", "الرميلة", "المنامة", "المصفوت",
            "الجزيرة الحمراء", "الراشدية 2", "النعيمية 2", "أبراج عجمان", "الحويلات",
            "الشامخة عجمان", "الزهراء", "النخيل", "العقة", "المحار", "المويهات عجمان"
        ]
    },
    "ras-al-khaimah": {
        "name": "رأس الخيمة",
        "name_en": "Ras Al Khaimah", 
        "areas": [
            "مدينة رأس الخيمة", "نخيل", "الحمرا", "الظيت", "شعم", "الغرة",
            "دقداقة", "معيريض", "مسافي", "وادي شعة", "الحمرانية", "المطار رأس الخيمة",
            "الحويلات رأس الخيمة", "القوز رأس الخيمة", "الرمس", "الفحيل", "القصر",
            "جلفار", "الحلة", "الأكواز", "الجزيرة الحمراء رأس الخيمة", "المحار رأس الخيمة"
        ]
    },
    "fujairah": {
        "name": "الفجيرة",
        "name_en": "Fujairah",
        "areas": [
            "مدينة الفجيرة", "دبا الفجيرة", "البديعة", "الحيل", "قدفع", "العقة",
            "المطاف", "سكمكم", "ميناء الفجيرة", "ساقرة", "الطيبة", "أولا",
            "حبحب", "الطويين", "الحلاة", "البثنة", "الفرفار", "البديع الفجيرة",
            "مسافي الفجيرة", "المربح", "أم الغافة", "الترفانة"
        ]
    },
    "umm-al-quwain": {
        "name": "أم القيوين",
        "name_en": "Umm Al Quwain",
        "areas": [
            "مدينة أم القيوين", "الراشد", "فلج المعلا", "الحرة", "الدار",
            "الابلة", "الدرر", "السليمي", "الكور", "البياضة", "السنية",
            "المرجان", "الأمير", "الضاحية"
        ]
    }
}

# Services data
SERVICES_DATA = {
    "towing": {
        "name": "خدمات الونش",
        "name_en": "Towing Services",
        "keywords": ["ونش", "سحب السيارات", "إنقاذ السيارات", "طوارئ الطريق"]
    },
    "maintenance": {
        "name": "صيانة السيارات", 
        "name_en": "Car Maintenance",
        "keywords": ["صيانة", "إصلاح السيارات", "خدمة دورية", "فحص السيارات"]
    },
    "spare-parts": {
        "name": "قطع الغيار",
        "name_en": "Spare Parts", 
        "keywords": ["قطع غيار", "قطع أصلية", "إكسسوارات السيارات", "أجزاء السيارات"]
    },
    "car-wash": {
        "name": "غسيل السيارات",
        "name_en": "Car Wash",
        "keywords": ["غسيل", "تنظيف السيارات", "تلميع", "تنظيف داخلي"]
    },
    "emergency": {
        "name": "خدمات الطوارئ",
        "name_en": "Emergency Services", 
        "keywords": ["طوارئ", "إسعافات أولية", "خدمة 24 ساعة", "طوارئ الطريق"]
    },
    "inspection": {
        "name": "فحص السيارات",
        "name_en": "Car Inspection",
        "keywords": ["فحص", "تقييم السيارات", "تقرير فني", "استشارات"]
    }
}

def generate_html_template(title, description, content, breadcrumb=""):
    """Generate HTML template for pages"""
    return f"""<!DOCTYPE html>
<html lang="ar" dir="rtl">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>{title} | خدمات السيارات الإمارات | 0562661500</title>
    <meta name="description" content="{description}">
    <meta name="keywords" content="{title}, خدمات السيارات, الإمارات, ونش, صيانة, قطع غيار, 0562661500">
    <meta name="robots" content="index, follow">
    <link rel="canonical" href="/{breadcrumb}">
    <link rel="stylesheet" href="../styles.css">
    <link href="https://fonts.googleapis.com/css2?family=Cairo:wght@300;400;600;700&display=swap" rel="stylesheet">
    <link rel="stylesheet" href="https://cdnjs.cloudflare.com/ajax/libs/font-awesome/6.0.0/css/all.min.css">
</head>
<body>
    <header class="header">
        <div class="container">
            <div class="header-top">
                <div class="contact-info">
                    <a href="tel:+971562661500" class="phone">
                        <i class="fas fa-phone"></i>
                        0562661500
                    </a>
                    <a href="https://wa.me/971562661500" class="whatsapp" target="_blank">
                        <i class="fab fa-whatsapp"></i>
                        واتساب
                    </a>
                </div>
            </div>
            <nav class="navbar">
                <div class="logo">
                    <h1><a href="../index.html" style="color: #1a365d; text-decoration: none;">خدمات السيارات الإمارات</a></h1>
                </div>
                <ul class="nav-menu">
                    <li><a href="../index.html" class="nav-link">الرئيسية</a></li>
                    <li><a href="../about.html" class="nav-link">من نحن</a></li>
                    <li><a href="../contact.html" class="nav-link">اتصل بنا</a></li>
                </ul>
            </nav>
        </div>
    </header>

    <div class="breadcrumb">
        <div class="container">
            <ul>
                <li><a href="../index.html">الرئيسية</a></li>
                {breadcrumb}
            </ul>
        </div>
    </div>

    <main class="article">
        <div class="container">
            <div class="article-content">
                {content}
            </div>
        </div>
    </main>

    <section class="contact-section">
        <div class="container">
            <h2 class="section-title">اتصل بنا الآن</h2>
            <div class="contact-content">
                <div class="contact-info">
                    <div class="contact-item">
                        <i class="fas fa-phone"></i>
                        <div>
                            <h4>اتصل بنا</h4>
                            <a href="tel:+971562661500">0562661500</a>
                        </div>
                    </div>
                    <div class="contact-item">
                        <i class="fab fa-whatsapp"></i>
                        <div>
                            <h4>واتساب</h4>
                            <a href="https://wa.me/971562661500" target="_blank">0562661500</a>
                        </div>
                    </div>
                </div>
                <div class="emergency-notice">
                    <h3>خدمة الطوارئ 24/7</h3>
                    <p>في حالة الطوارئ، اتصل بنا فوراً على الرقم 0562661500</p>
                    <div class="emergency-buttons">
                        <a href="tel:+971562661500" class="btn btn-emergency">
                            <i class="fas fa-phone"></i>
                            اتصل فوراً
                        </a>
                        <a href="https://wa.me/971562661500?text=مرحبا، أحتاج خدمة طوارئ" class="btn btn-whatsapp" target="_blank">
                            <i class="fab fa-whatsapp"></i>
                            واتساب طوارئ
                        </a>
                    </div>
                </div>
            </div>
        </div>
    </section>

    <div class="whatsapp-float">
        <a href="https://wa.me/971562661500?text=مرحبا، أرغب في الاستفسار عن خدماتكم" target="_blank">
            <i class="fab fa-whatsapp"></i>
        </a>
    </div>

    <script src="../script.js"></script>
</body>
</html>"""

def create_emirate_page(emirate_key, emirate_data):
    """Create main emirate page"""
    title = f"خدمات السيارات في {emirate_data['name']} | ونش {emirate_data['name']} | 0562661500"
    description = f"أفضل خدمات السيارات في {emirate_data['name']}. ونش {emirate_data['name']}, صيانة السيارات, قطع الغيار, خدمات الطوارئ 24/7. اتصل الآن: 0562661500"
    
    content = f"""
    <h1 class="article-title">خدمات السيارات في إمارة {emirate_data['name']}</h1>
    <div class="article-meta">
        <span>خدمة 24/7 | اتصل الآن: 0562661500</span>
    </div>
    
    <div class="article-text">
        <h2>لماذا نحن الأفضل في خدمات السيارات في {emirate_data['name']}؟</h2>
        <p>نحن نقدم أفضل خدمات السيارات في إمارة {emirate_data['name']} مع فريق محترف من الفنيين المدربين وأحدث المعدات. خدماتنا متوفرة على مدار 24 ساعة طوال أيام الأسبوع لضمان حصولكم على الدعم عند الحاجة.</p>
        
        <h3>خدماتنا في {emirate_data['name']}:</h3>
        <ul>
            <li><strong>خدمات الونش:</strong> سحب وإنقاذ السيارات في جميع أنحاء {emirate_data['name']}</li>
            <li><strong>صيانة السيارات:</strong> صيانة دورية وإصلاحات طارئة</li>
            <li><strong>قطع الغيار:</strong> قطع غيار أصلية ومضمونة لجميع الماركات</li>
            <li><strong>غسيل السيارات:</strong> خدمات التنظيف المتنقلة</li>
            <li><strong>فحص السيارات:</strong> فحص شامل قبل الشراء</li>
            <li><strong>خدمات الطوارئ:</strong> استجابة سريعة للطوارئ</li>
        </ul>
        
        <h3>المناطق التي نخدمها في {emirate_data['name']}:</h3>
        <div class="areas-grid" style="display: grid; grid-template-columns: repeat(auto-fit, minmax(200px, 1fr)); gap: 10px; margin: 20px 0;">
            {''.join([f'<div class="area-item" style="background: #f8f9fa; padding: 10px; border-radius: 5px; border-right: 3px solid #e53e3e;"><strong>{area}</strong></div>' for area in emirate_data['areas'][:20]])}
        </div>
        
        <h3>لماذا تختارنا؟</h3>
        <ul>
            <li>خبرة أكثر من 10 سنوات في مجال خدمات السيارات</li>
            <li>فريق من الفنيين المعتمدين والمدربين</li>
            <li>أسعار منافسة وشفافة</li>
            <li>ضمان على جميع الخدمات</li>
            <li>استجابة سريعة - نصل إليكم في أقل من 30 دقيقة</li>
            <li>خدمة عملاء ممتازة</li>
        </ul>
        
        <h3>أرقام الاتصال والطوارئ:</h3>
        <div class="contact-numbers" style="background: #1a365d; color: white; padding: 20px; border-radius: 8px; text-align: center; margin: 20px 0;">
            <h4 style="color: #ffd700;">خدمة 24/7 في {emirate_data['name']}</h4>
            <p style="font-size: 1.2em; margin: 10px 0;"><i class="fas fa-phone" style="color: #ffd700;"></i> هاتف: 0562661500</p>
            <p style="font-size: 1.2em; margin: 10px 0;"><i class="fab fa-whatsapp" style="color: #25d366;"></i> واتساب: 0562661500</p>
            <p>استجابة فورية لجميع طلباتكم في {emirate_data['name']}</p>
        </div>
        
        <h3>معلومات عن إمارة {emirate_data['name']}:</h3>
        <p>إمارة {emirate_data['name']} هي واحدة من أهم إمارات دولة الإمارات العربية المتحدة، وتشهد نمواً مستمراً في قطاع النقل والمواصلات. نحن نفخر بخدمة سكان ومقيمي {emirate_data['name']} بأعلى معايير الجودة والاحترافية.</p>
        
        <h3>نصائح لصيانة السيارات في {emirate_data['name']}:</h3>
        <ol>
            <li>فحص مستوى الزيت بانتظام، خاصة في الطقس الحار</li>
            <li>فحص ضغط الإطارات أسبوعياً</li>
            <li>تغيير فلتر الهواء كل 6 أشهر</li>
            <li>فحص نظام التبريد قبل فصل الصيف</li>
            <li>الحفاظ على نظافة السيارة من الرمال</li>
        </ol>
        
        <div class="emergency-alert" style="background: #e53e3e; color: white; padding: 15px; border-radius: 5px; margin: 20px 0; text-align: center;">
            <h4><i class="fas fa-exclamation-triangle"></i> طوارئ السيارات في {emirate_data['name']}</h4>
            <p>في حالة تعطل سيارتكم أو حاجتكم لخدمة طوارئ في {emirate_data['name']}, اتصلوا بنا فوراً على الرقم <strong>0562661500</strong></p>
        </div>
    </div>
    """
    
    breadcrumb = f'<li><a href="{emirate_key}.html">{emirate_data["name"]}</a></li>'
    
    return generate_html_template(title, description, content, breadcrumb)

def create_area_page(emirate_key, emirate_data, area):
    """Create page for specific area within emirate"""
    title = f"خدمات السيارات في {area} | ونش {area} | {emirate_data['name']} | 0562661500"
    description = f"خدمات السيارات المتخصصة في {area}, {emirate_data['name']}. ونش {area}, صيانة, قطع غيار, طوارئ 24/7. خدمة سريعة ومضمونة. اتصل: 0562661500"
    
    content = f"""
    <h1 class="article-title">خدمات السيارات في منطقة {area}</h1>
    <div class="article-meta">
        <span>نخدم {area}, {emirate_data['name']} | خدمة 24/7</span>
    </div>
    
    <div class="article-text">
        <h2>خدمات السيارات المتخصصة في {area}</h2>
        <p>نحن نقدم خدمات السيارات الشاملة في منطقة {area} بإمارة {emirate_data['name']}. فريقنا المحترف جاهز لخدمتكم على مدار الساعة بأحدث المعدات وأفضل الأسعار.</p>
        
        <h3>لماذا نحن الأفضل في {area}؟</h3>
        <ul>
            <li>معرفة ممتازة بطرق ومواقع {area}</li>
            <li>وصول سريع إلى موقعكم في أقل من 25 دقيقة</li>
            <li>فريق فني متخصص ومدرب</li>
            <li>أسعار تنافسية ومناسبة لجميع العملاء</li>
            <li>ضمان على جميع أعمال الصيانة والإصلاح</li>
        </ul>
        
        <h3>خدماتنا الرئيسية في {area}:</h3>
        <div style="display: grid; grid-template-columns: repeat(auto-fit, minmax(250px, 1fr)); gap: 20px; margin: 20px 0;">
            <div style="border: 1px solid #ddd; padding: 15px; border-radius: 5px;">
                <h4 style="color: #e53e3e;"><i class="fas fa-truck"></i> ونش {area}</h4>
                <p>خدمة سحب السيارات المتعطلة في {area} على مدار الساعة</p>
            </div>
            <div style="border: 1px solid #ddd; padding: 15px; border-radius: 5px;">
                <h4 style="color: #e53e3e;"><i class="fas fa-tools"></i> صيانة السيارات</h4>
                <p>صيانة دورية وإصلاحات طارئة في {area}</p>
            </div>
            <div style="border: 1px solid #ddd; padding: 15px; border-radius: 5px;">
                <h4 style="color: #e53e3e;"><i class="fas fa-cog"></i> قطع الغيار</h4>
                <p>قطع غيار أصلية لجميع أنواع السيارات في {area}</p>
            </div>
            <div style="border: 1px solid #ddd; padding: 15px; border-radius: 5px;">
                <h4 style="color: #e53e3e;"><i class="fas fa-car-wash"></i> غسيل السيارات</h4>
                <p>خدمة غسيل السيارات المتنقلة في {area}</p>
            </div>
        </div>
        
        <h3>مواقعنا في {area}:</h3>
        <p>نغطي جميع شوارع وأحياء {area} بما في ذلك:</p>
        <ul>
            <li>الشوارع الرئيسية في {area}</li>
            <li>الأحياء السكنية في {area}</li>
            <li>المجمعات التجارية والمولات في {area}</li>
            <li>المناطق الصناعية في {area}</li>
        </ul>
        
        <h3>أوقات الذروة في {area}:</h3>
        <p>نعلم أن منطقة {area} تشهد ازدحاماً مرورياً في أوقات معينة، لذلك نحرص على:</p>
        <ul>
            <li>التواجد في المواقع الاستراتيجية خلال أوقات الذروة</li>
            <li>استخدام طرق بديلة للوصول السريع</li>
            <li>التنسيق مع إدارة المرور لضمان الخدمة السلسة</li>
        </ul>
        
        <div class="service-hours" style="background: #f8f9fa; padding: 20px; border-radius: 8px; margin: 20px 0;">
            <h4 style="color: #1a365d;">ساعات الخدمة في {area}:</h4>
            <p><i class="fas fa-clock" style="color: #e53e3e;"></i> <strong>24 ساعة، 7 أيام في الأسبوع</strong></p>
            <p><i class="fas fa-phone" style="color: #e53e3e;"></i> <strong>رقم الطوارئ: 0562661500</strong></p>
            <p><i class="fab fa-whatsapp" style="color: #25d366;"></i> <strong>واتساب: 0562661500</strong></p>
        </div>
        
        <h3>التقييمات والشهادات:</h3>
        <p>حصلنا على ثقة عملائنا في {area} من خلال:</p>
        <ul>
            <li>خدمة عملاء ممتازة ومتجاوبة</li>
            <li>شفافية في الأسعار</li>
            <li>جودة عالية في الخدمات</li>
            <li>الالتزام بالمواعيد</li>
        </ul>
        
        <div class="call-to-action" style="background: linear-gradient(135deg, #667eea 0%, #764ba2 100%); color: white; padding: 30px; border-radius: 10px; text-align: center; margin: 30px 0;">
            <h3>تحتاج خدمة في {area}؟</h3>
            <p>لا تتردد في الاتصال بنا الآن للحصول على خدمة سريعة ومضمونة</p>
            <div style="margin-top: 20px;">
                <a href="tel:+971562661500" class="btn btn-emergency" style="margin: 5px; padding: 15px 25px; background: #e53e3e; color: white; text-decoration: none; border-radius: 5px; display: inline-block;">
                    <i class="fas fa-phone"></i> اتصل الآن: 0562661500
                </a>
                <a href="https://wa.me/971562661500?text=أحتاج خدمة في {area}" class="btn btn-whatsapp" style="margin: 5px; padding: 15px 25px; background: #25d366; color: white; text-decoration: none; border-radius: 5px; display: inline-block;" target="_blank">
                    <i class="fab fa-whatsapp"></i> واتساب
                </a>
            </div>
        </div>
    </div>
    """
    
    breadcrumb = f'<li><a href="../emirates/{emirate_key}.html">{emirate_data["name"]}</a></li><li>{area}</li>'
    
    return generate_html_template(title, description, content, breadcrumb)

def create_service_page(service_key, service_data):
    """Create service-specific page"""
    title = f"{service_data['name']} في الإمارات | خدمة 24/7 | 0562661500"
    description = f"أفضل {service_data['name']} في دولة الإمارات العربية المتحدة. خدمة احترافية على مدار الساعة في جميع الإمارات. اتصل الآن: 0562661500"
    
    content = f"""
    <h1 class="article-title">{service_data['name']} في دولة الإمارات</h1>
    <div class="article-meta">
        <span>خدمة متخصصة | متوفرة 24/7 في جميع الإمارات</span>
    </div>
    
    <div class="article-text">
        <h2>لماذا نحن الأفضل في {service_data['name']}؟</h2>
        <p>نقدم أفضل خدمات {service_data['name']} في دولة الإمارات العربية المتحدة بأحدث التقنيات وأعلى معايير الجودة. فريقنا من الخبراء مدرب على أعلى مستوى لضمان حصولكم على خدمة استثنائية.</p>
        
        <h3>خدماتنا في {service_data['name']}:</h3>
        <div style="display: grid; grid-template-columns: repeat(auto-fit, minmax(300px, 1fr)); gap: 20px; margin: 20px 0;">
            {''.join([f'<div style="border: 1px solid #ddd; padding: 20px; border-radius: 8px;"><h4 style="color: #e53e3e;">{keyword}</h4><p>خدمات متخصصة في {keyword} لجميع أنواع السيارات</p></div>' for keyword in service_data['keywords']])}
        </div>
        
        <h3>الإمارات التي نخدمها:</h3>
        <ul>
            {''.join([f'<li><strong>{emirate["name"]}:</strong> {service_data["name"]} في جميع مناطق ومدن {emirate["name"]}</li>' for emirate in EMIRATES_DATA.values()])}
        </ul>
        
        <h3>مميزات خدماتنا:</h3>
        <ul>
            <li><strong>خدمة 24/7:</strong> متوفرون على مدار الساعة طوال أيام الأسبوع</li>
            <li><strong>استجابة سريعة:</strong> نصل إليكم في أقل من 30 دقيقة</li>
            <li><strong>فريق محترف:</strong> فنيون مدربون ومعتمدون</li>
            <li><strong>أسعار تنافسية:</strong> أسعار عادلة وشفافة</li>
            <li><strong>ضمان الجودة:</strong> ضمان على جميع الخدمات</li>
            <li><strong>أحدث المعدات:</strong> نستخدم أحدث التقنيات والمعدات</li>
        </ul>
        
        <h3>كيفية طلب خدمة {service_data['name']}:</h3>
        <ol>
            <li><strong>اتصل بنا:</strong> على الرقم 0562661500</li>
            <li><strong>وصف المشكلة:</strong> أخبرنا بما تحتاجونه</li>
            <li><strong>تحديد الموقع:</strong> أرسلوا لنا موقعكم</li>
            <li><strong>الانتظار:</strong> سنصل إليكم في أسرع وقت</li>
            <li><strong>الخدمة:</strong> تلقوا الخدمة المطلوبة</li>
            <li><strong>الدفع:</strong> ادفعوا بعد إنجاز العمل</li>
        </ol>
        
        <div class="pricing-info" style="background: #f8f9fa; padding: 20px; border-radius: 8px; margin: 20px 0;">
            <h4 style="color: #1a365d;">معلومات الأسعار:</h4>
            <ul>
                <li>أسعار تنافسية ومناسبة لجميع الفئات</li>
                <li>لا توجد رسوم خفية</li>
                <li>تقدير مجاني للخدمة</li>
                <li>خصومات للعملاء المتكررين</li>
                <li>أسعار خاصة للشركات</li>
            </ul>
        </div>
        
        <h3>نصائح مهمة للعملاء:</h3>
        <div style="background: #fff3cd; border: 1px solid #ffeaa7; padding: 15px; border-radius: 5px; margin: 20px 0;">
            <ul>
                <li>احتفظوا برقمنا في هاتفكم للطوارئ: 0562661500</li>
                <li>وصفوا المشكلة بوضوح عند الاتصال</li>
                <li>تأكدوا من أن موقعكم واضح ومحدد</li>
                <li>ابقوا في مكان آمن حتى وصولنا</li>
                <li>احتفظوا بأوراق السيارة معكم</li>
            </ul>
        </div>
        
        <div class="emergency-contact" style="background: #1a365d; color: white; padding: 25px; border-radius: 10px; text-align: center; margin: 30px 0;">
            <h3 style="color: #ffd700; margin-bottom: 15px;">تحتاج {service_data['name']} فوراً؟</h3>
            <p style="margin-bottom: 20px;">فريقنا جاهز لخدمتكم على مدار الساعة</p>
            <p style="font-size: 1.3em; margin: 10px 0;"><i class="fas fa-phone"></i> <strong>0562661500</strong></p>
            <p style="font-size: 1.3em; margin: 10px 0;"><i class="fab fa-whatsapp"></i> <strong>واتساب: 0562661500</strong></p>
        </div>
    </div>
    """
    
    breadcrumb = f'<li><a href="../services/{service_key}.html">{service_data["name"]}</a></li>'
    
    return generate_html_template(title, description, content, breadcrumb)

def create_service_emirate_page(service_key, service_data, emirate_key, emirate_data):
    """Create service + emirate combination page"""
    title = f"{service_data['name']} في {emirate_data['name']} | {' | '.join(service_data['keywords'])} {emirate_data['name']} | 0562661500"
    description = f"{service_data['name']} المتخصصة في {emirate_data['name']}. {' و'.join(service_data['keywords'])} في جميع مناطق {emirate_data['name']}. خدمة سريعة 24/7. اتصل: 0562661500"
    
    content = f"""
    <h1 class="article-title">{service_data['name']} في إمارة {emirate_data['name']}</h1>
    <div class="article-meta">
        <span>{service_data['name']} متخصصة | {emirate_data['name']} | خدمة 24/7</span>
    </div>
    
    <div class="article-text">
        <h2>أفضل {service_data['name']} في {emirate_data['name']}</h2>
        <p>نحن الرواد في مجال {service_data['name']} في إمارة {emirate_data['name']}، حيث نقدم خدمات عالية الجودة تلبي جميع احتياجاتكم بأسرع وقت وأفضل الأسعار.</p>
        
        <h3>خدماتنا المتخصصة في {emirate_data['name']}:</h3>
        <div style="display: grid; grid-template-columns: repeat(auto-fit, minmax(280px, 1fr)); gap: 15px; margin: 20px 0;">
            {''.join([f'<div style="background: #f8f9fa; padding: 15px; border-radius: 5px; border-right: 4px solid #e53e3e;"><h4 style="color: #1a365d; margin-bottom: 10px;">{keyword} في {emirate_data["name"]}</h4><p style="color: #666;">{keyword} احترافية لجميع أنواع السيارات في {emirate_data["name"]}</p></div>' for keyword in service_data['keywords']])}
        </div>
        
        <h3>المناطق التي نخدمها في {emirate_data['name']}:</h3>
        <div style="background: white; padding: 20px; border-radius: 8px; box-shadow: 0 2px 10px rgba(0,0,0,0.1); margin: 20px 0;">
            <div style="display: grid; grid-template-columns: repeat(auto-fit, minmax(200px, 1fr)); gap: 10px;">
                {''.join([f'<div style="padding: 8px; background: #f1f3f4; border-radius: 4px; text-align: center;"><strong>{area}</strong></div>' for area in emirate_data['areas'][:15]])}
            </div>
        </div>
        
        <h3>لماذا نحن الأفضل في {service_data['name']} في {emirate_data['name']}؟</h3>
        <ul>
            <li><strong>خبرة محلية:</strong> معرفة عميقة بطرق ومناطق {emirate_data['name']}</li>
            <li><strong>استجابة سريعة:</strong> وصول خلال 20-30 دقيقة في {emirate_data['name']}</li>
            <li><strong>فريق مختص:</strong> فنيون متخصصون في {service_data['name']}</li>
            <li><strong>تغطية شاملة:</strong> نخدم جميع مناطق {emirate_data['name']}</li>
            <li><strong>خدمة مستمرة:</strong> متوفرون 24 ساعة في {emirate_data['name']}</li>
        </ul>
        
        <h3>أوقات الذروة وحالة المرور في {emirate_data['name']}:</h3>
        <p>نحن على دراية تامة بأوقات الذروة وحالة المرور في {emirate_data['name']}, لذلك:</p>
        <ul>
            <li>نتواجد في نقاط استراتيجية خلال أوقات الذروة</li>
            <li>نستخدم تطبيقات المرور لاختيار أفضل الطرق</li>
            <li>نخطط للوصول إليكم في أسرع وقت ممكن</li>
            <li>نتعاون مع السلطات المحلية في {emirate_data['name']}</li>
        </ul>
        
        <div style="background: linear-gradient(45deg, #667eea, #764ba2); color: white; padding: 25px; border-radius: 10px; margin: 25px 0;">
            <h4 style="color: #ffd700; text-align: center; margin-bottom: 15px;">خدمة {service_data['name']} المميزة في {emirate_data['name']}</h4>
            <div style="display: grid; grid-template-columns: repeat(auto-fit, minmax(200px, 1fr)); gap: 15px; text-align: center;">
                <div>
                    <i class="fas fa-clock" style="font-size: 2em; color: #ffd700; margin-bottom: 10px;"></i>
                    <p><strong>خدمة 24/7</strong><br>متوفرون دائماً في {emirate_data['name']}</p>
                </div>
                <div>
                    <i class="fas fa-map-marker-alt" style="font-size: 2em; color: #ffd700; margin-bottom: 10px;"></i>
                    <p><strong>تغطية شاملة</strong><br>جميع مناطق {emirate_data['name']}</p>
                </div>
                <div>
                    <i class="fas fa-users" style="font-size: 2em; color: #ffd700; margin-bottom: 10px;"></i>
                    <p><strong>فريق محترف</strong><br>خبراء في {service_data['name']}</p>
                </div>
            </div>
        </div>
        
        <h3>حالات طوارئ {service_data['name']} في {emirate_data['name']}:</h3>
        <p>في حالات الطوارئ المتعلقة بـ {service_data['name']} في {emirate_data['name']}, نحن نضمن:</p>
        <ul>
            <li>استجابة فورية للاتصال</li>
            <li>وصول سريع إلى موقع الحادث</li>
            <li>تقييم سريع للوضع</li>
            <li>حل مؤقت إذا لزم الأمر</li>
            <li>خدمة شاملة لحل المشكلة</li>
        </ul>
        
        <div class="testimonial" style="background: #f8f9fa; padding: 20px; border-radius: 8px; border-right: 4px solid #e53e3e; margin: 20px 0;">
            <h4 style="color: #1a365d;">رأي عملائنا في {emirate_data['name']}:</h4>
            <p style="font-style: italic; color: #666;">"خدمة ممتازة وسريعة. وصلوا إلى {emirate_data['name']} في وقت قياسي وحلوا المشكلة بكفاءة عالية. أنصح الجميع بالتعامل معهم."</p>
            <p style="text-align: left; margin-top: 10px; color: #999;">- عميل من {emirate_data['name']}</p>
        </div>
        
        <div class="contact-cta" style="background: #e53e3e; color: white; padding: 30px; border-radius: 10px; text-align: center; margin: 30px 0;">
            <h3 style="margin-bottom: 15px;">تحتاج {service_data['name']} في {emirate_data['name']}؟</h3>
            <p style="margin-bottom: 20px; opacity: 0.9;">اتصل بنا الآن للحصول على خدمة فورية ومضمونة</p>
            <div style="display: flex; justify-content: center; gap: 15px; flex-wrap: wrap;">
                <a href="tel:+971562661500" style="background: white; color: #e53e3e; padding: 15px 25px; border-radius: 5px; text-decoration: none; font-weight: bold; display: inline-flex; align-items: center; gap: 8px;">
                    <i class="fas fa-phone"></i> 0562661500
                </a>
                <a href="https://wa.me/971562661500?text=أحتاج {service_data['name']} في {emirate_data['name']}" style="background: #25d366; color: white; padding: 15px 25px; border-radius: 5px; text-decoration: none; font-weight: bold; display: inline-flex; align-items: center; gap: 8px;" target="_blank">
                    <i class="fab fa-whatsapp"></i> واتساب
                </a>
            </div>
        </div>
    </div>
    """
    
    breadcrumb = f'<li><a href="../services/{service_key}.html">{service_data["name"]}</a></li><li><a href="../emirates/{emirate_key}.html">{emirate_data["name"]}</a></li>'
    
    return generate_html_template(title, description, content, breadcrumb)

def main():
    """Main function to generate all pages"""
    print("بدء إنشاء موقع خدمات السيارات الإمارات...")
    
    # Track number of pages created
    pages_created = 0
    
    # Create main emirate pages
    print("إنشاء صفحات الإمارات الرئيسية...")
    for emirate_key, emirate_data in EMIRATES_DATA.items():
        file_path = os.path.join(BASE_DIR, "emirates", f"{emirate_key}.html")
        content = create_emirate_page(emirate_key, emirate_data)
        
        with open(file_path, 'w', encoding='utf-8') as f:
            f.write(content)
        pages_created += 1
        print(f"تم إنشاء: {file_path}")
    
    # Create area pages for each emirate
    print("إنشاء صفحات المناطق...")
    for emirate_key, emirate_data in EMIRATES_DATA.items():
        emirate_dir = os.path.join(BASE_DIR, "areas", emirate_key)
        os.makedirs(emirate_dir, exist_ok=True)
        
        for area in emirate_data['areas']:
            # Create safe filename
            area_filename = area.replace(' ', '-').replace('/', '-') + '.html'
            file_path = os.path.join(emirate_dir, area_filename)
            content = create_area_page(emirate_key, emirate_data, area)
            
            with open(file_path, 'w', encoding='utf-8') as f:
                f.write(content)
            pages_created += 1
    
    print(f"تم إنشاء {pages_created} صفحة للمناطق")
    
    # Create service pages
    print("إنشاء صفحات الخدمات...")
    for service_key, service_data in SERVICES_DATA.items():
        file_path = os.path.join(BASE_DIR, "services", f"{service_key}.html")
        content = create_service_page(service_key, service_data)
        
        with open(file_path, 'w', encoding='utf-8') as f:
            f.write(content)
        pages_created += 1
        print(f"تم إنشاء: {file_path}")
    
    # Create service + emirate combination pages
    print("إنشاء صفحات الخدمات + الإمارات...")
    for service_key, service_data in SERVICES_DATA.items():
        service_dir = os.path.join(BASE_DIR, "services", service_key)
        os.makedirs(service_dir, exist_ok=True)
        
        for emirate_key, emirate_data in EMIRATES_DATA.items():
            file_path = os.path.join(service_dir, f"{emirate_key}.html")
            content = create_service_emirate_page(service_key, service_data, emirate_key, emirate_data)
            
            with open(file_path, 'w', encoding='utf-8') as f:
                f.write(content)
            pages_created += 1
    
    # Create service + area combination pages (for major areas)
    print("إنشاء صفحات الخدمات + المناطق...")
    for service_key, service_data in SERVICES_DATA.items():
        service_areas_dir = os.path.join(BASE_DIR, "services", service_key, "areas")
        os.makedirs(service_areas_dir, exist_ok=True)
        
        for emirate_key, emirate_data in EMIRATES_DATA.items():
            # Create pages for top 10 areas of each emirate
            for area in emirate_data['areas'][:10]:
                area_filename = f"{emirate_key}-{area.replace(' ', '-').replace('/', '-')}.html"
                file_path = os.path.join(service_areas_dir, area_filename)
                
                title = f"{service_data['name']} في {area} | {emirate_data['name']} | 0562661500"
                description = f"{service_data['name']} متخصصة في {area}, {emirate_data['name']}. خدمة احترافية وسريعة. متوفرون 24/7. اتصل الآن: 0562661500"
                
                content = f"""
                <h1 class="article-title">{service_data['name']} في {area}</h1>
                <div class="article-meta">
                    <span>{area}, {emirate_data['name']} | خدمة مخصصة 24/7</span>
                </div>
                
                <div class="article-text">
                    <h2>{service_data['name']} الاحترافية في {area}</h2>
                    <p>نقدم أفضل {service_data['name']} في منطقة {area} بإمارة {emirate_data['name']}. فريقنا المتخصص جاهز لخدمتكم على مدار الساعة بأحدث المعدات وأسرع الحلول.</p>
                    
                    <h3>خصائص خدمتنا في {area}:</h3>
                    <ul>
                        {''.join([f'<li><strong>{keyword}:</strong> خدمة متقدمة في {keyword} لسكان {area}</li>' for keyword in service_data['keywords']])}
                    </ul>
                    
                    <h3>تغطيتنا في {area}:</h3>
                    <p>نغطي جميع أجزاء {area} بما في ذلك الشوارع الرئيسية والفرعية، المجمعات السكنية، والمراكز التجارية.</p>
                    
                    <div style="background: #1a365d; color: white; padding: 25px; border-radius: 10px; text-align: center; margin: 30px 0;">
                        <h3 style="color: #ffd700;">خدمة فورية في {area}</h3>
                        <p>اتصلوا بنا الآن للحصول على {service_data['name']} في {area}</p>
                        <p style="font-size: 1.2em; margin: 15px 0;"><strong>0562661500</strong></p>
                    </div>
                </div>
                """
                
                breadcrumb = f'<li><a href="../../{service_key}.html">{service_data["name"]}</a></li><li><a href="../../../emirates/{emirate_key}.html">{emirate_data["name"]}</a></li><li>{area}</li>'
                html_content = generate_html_template(title, description, content, breadcrumb)
                
                with open(file_path, 'w', encoding='utf-8') as f:
                    f.write(html_content)
                pages_created += 1
    
    print(f"\n✅ تم إنشاء {pages_created} صفحة بنجاح!")
    print(f"📁 الملفات محفوظة في: {BASE_DIR}")
    print("🌐 الموقع جاهز للاستخدام!")

if __name__ == "__main__":
    main()