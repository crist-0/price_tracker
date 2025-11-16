import json
from bs4 import BeautifulSoup
from requests import get
class Scrapy():


    def scraper(self,url):
        result = get(url=url)
        
        # print(result.text)
        flag = 0

        soup = BeautifulSoup(result.text, "html5lib")
        flag = url.find("udemy")

        if flag == -1:
            content = soup.find_all(type="application/ld+json")[2].contents[0]
            print(content)
            print('\n')
            data = json.loads(content)

            price = data['offers']['price']
            return price
        
        else:
            content = soup.find(id="schema_markup").script.contents
            data = content[0]
            parsed_data = json.loads(data)
            print(parsed_data)
            keys_list = list(parsed_data.keys())
            price = parsed_data['@graph'][0]['offers'][0]['price']
            return price


        
        
        # https://appsumo.com/products/monthly1k/    
        # print(soup.prettify())
        # print(soup.find(id="schema_markup"))
        # print(soup.find(id="schema_markup").script)
        # print("\n\n\n\n\n")
        # content = '''['{"@context": "http://schema.org", "@graph": [{"@type": "Course", "@context": "http://schema.org", "aggregateRating": {"@type": "AggregateRating", "ratingValue": "4.4", "ratingCount": 2912, "bestRating": 5, "worstRating": 0.5}, "author": [{"@type": "Person", "name": "TECH SCHOOL"}], "@id": "https://www.udemy.com/course/backend-master-class-golang-postgresql-kubernetes/", "name": "Backend Master Class [Golang + Postgres + Kubernetes + gRPC]", "description": "Learn everything about backend web development: Golang, Postgres, Redis, Gin, gRPC, Docker, Kubernetes, AWS, CI/CD", "about": {"@type": "Thing", "name": ["Development", "Back End Web Development"]}, "datePublished": "N/A", "educationalLevel": 0, "isAccessibleForFree": false, "image": "https://img-c.udemycdn.com/course/750x422/3959106_03de_6.jpg", "inLanguage": "en", "hasCourseInstance": {"@type": "CourseInstance", "courseMode": "Online", "courseWorkload": "PT18H51M", "instructor": [{"@type": "Person", "name": "TECH SCHOOL"}]}, "offers": [{"@type": "Offer", "category": "Paid", "price": 589.0, "priceCurrency": "INR"}, {"@type": "Offer", "category": "Subscription"}], "provider": {"@type": "Organization", "name": "TECH SCHOOL", "sameAs": "www.udemy.com/user/tech-school/"}, "educationalCredentialAwarded": {"@type": "EducationalOccupationalCredential", "name": "Udemy Certificate", "credentialCategory": "Certificate", "url": "https://support.udemy.com/hc/en-us/sections/360011037194-Certificates-of-Completion?type=student"}, "publisher": {"@type": "Organization", "name": "Udemy", "sameAs": "https://en.wikipedia.org/wiki/Udemy", "url": "https://www.udemy.com"}, "teaches": ["Design database schema using DBML and automatically generate SQL code from it", "Deeply understand the DB isolation levels, transactions and how to avoid deadlock", "Automatically generate Golang code to interact with the database", "Develop a RESTful backend web service using the Gin framework", "Secure the APIs with user authentication, JWT and PASETO", "Write stronger test set with high coverage using interfaces and mocking", "Build a minimal Docker image for deployment and use Docker-compose for development", "Set up Github Action to automatically build and deploy the app to AWS Kubernetes cluster"], "syllabusSections": [{"@type": "Syllabus", "name": "Working with database [Postgres + SQLC]", "timeRequired": "PT3H19M40S"}, {"@type": "Syllabus", "name": "Building RESTful HTTP JSON API [Gin + JWT + PASETO]", "timeRequired": "PT3H32M25S"}, {"@type": "Syllabus", "name": "Deploying the application to production [Docker + Kubernetes + AWS]", "timeRequired": "PT3H22M6S"}, {"@type": "Syllabus", "name": "Advanced Backend Topics [Sessions + gRPC]", "timeRequired": "PT3H50M52S"}, {"@type": "Syllabus", "name": "Asynchronous processing with background workers [Asynq + Redis]", "timeRequired": "PT2H32M58S"}, {"@type": "Syllabus", "name": "Improve the stability and security of the server [PGX + RBAC + CORS]", "timeRequired": "PT2H13M9.5S"}], "availableLanguage": ["English", "Arabic [Auto]", "Dutch [Auto]", "German [Auto]", "Indonesian [Auto]", "Italian [Auto]", "Japanese [Auto]", "Korean [Auto]", "Polish [Auto]", "Portuguese [Auto]", "Romanian [Auto]", "Simplified Chinese [Auto]", "Spanish [Auto]", "Swedish [Auto]", "Turkish [Auto]", "Vietnamese [Auto]"], "audience": {"@type": "Audience", "audienceType": ["Anyone who wants to learn about backend web service development using Golang, Postgres, Docker & Kubernetes", "The course is designed so that even a beginner with very basic programming skills can understand", "But I\'m sure even developers with more experienced (intermediate level) can still learn something new"]}}, {"@context": "http://schema.org", "@type": "BreadcrumbList", "itemListElement": [{"@type": "ListItem", "position": 1, "name": "Development", "item": "https://www.udemy.com/courses/development/"}, {"@type": "ListItem", "position": 2, "name": "Web Development", "item": "https://www.udemy.com/courses/development/web-development/"}, {"@type": "ListItem", "position": 3, "name": "Back End Web Development", "item": "https://www.udemy.com/topic/back-end-web-development/"}]}]}'] '''
        # print(content[3])
        # data = json.loads(content)
        # print(data)

        # print(content[0])
        print(price)


scrape = Scrapy()
scrape.scraper(url="https://www.udemy.com/course/backend-master-class-golang-postgresql-kubernetes/?couponCode=MT250915G2#instructor-1")