import smtplib

from settings import settings

class EmailService:
    def service(self,usr_name, usr_email, old_price, new_price, product_name, product_url):

        client = smtplib.SMTP('smtp.gmail.com',587)

        client.starttls()
        
        client.login(settings.email_id,settings.email_password)

        message = f" Hello {usr_name} \n , Your Product {product_name} url : {product_url} \n has dropped from  ₹{old_price} to  ₹{new_price}"

        client.sendmail(settings.email_id,usr_email,message)
        
        client.quit()