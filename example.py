#!/usr/bin/env python3

from richconsole.simple import *

with Resume():
    with ContactInfo():
        
        Author("Manuel Vio")
        
        JobTitle("🌵 Señor Fullstack Developer 🌵")
        
        Statement("""Having over 24 years of experience as a developer I have a strong opinion on how software development should be: fun and engaging.
This, coupled with the fact that the "code is more read than written" led me to think that it could also be expressive, so I decided to write my resume in an executable form while trying to preserve its readability.""")
        
        City("Italy")                           | Email("manuelvio74@gmail.com")
        Github("https://github.com/manuelvio")      | LinkedIn("https://it.linkedin.com/in/manuelvio")

    
    with AreasOfExpertise():
        
        Areas("Web development", "Team leading", "Prototyping and Software design", "ERP integration", "System administration", "Natural Language Processing", "Baboon taming")

   
    with WorkExperience():

        Position("Senior Fullstack developer")
        Employer("MegaEmployer srl", since="01/2021", to="Now", where="Udine")
        Achievements(
            "Developed Digital Zumpappero, a strategic application for the large-scale retail trade about dematerialized flyer web distribution",

            "Mantained a business core e-commerce site",

            "Developed an integration layer between GoulashDAM, our custom Digital Asset Manager solution, and Endistract Stitch workflow automation platform",

            "Contributed to leverage process workflows automation"
        )


        Position("Senior Fullstack developer, IT supervisor")
        Employer("UltraEmployer srl", since="05/2017", to="12/2020", where="Bugliano")
        Achievements(
            "Led analysis of ERP adopting phase",

            "Developed tools used to improve workflows",

            "Managed system hardware at all levels, including servers, network infrastructure and production units integration"
        )        


        Position("Senior Fullstack developer")
        Employer("HardWork srl", since="02/2009", to="05/2017", where="Udine")
        Achievements(
            "Developed a multitenant web application in a bank environment connected to several kiosks placed at branches."
            "It aided writing, managing and distribution of docuemnts about Banking and financial services transparency standards",

            "Developed several web applications including meeting managing and conducting, risk analysis databases, complex file workflows management systems",

            "Leveraged team workflows introducing Continuous Integration systems and project management tools"
        )        


    with Education():

        Degree("Industrial Information Technology", institute="ITIS Rocco Sifredda, Bugliano", year="1993")

        Course("Linux system administration", institute="Regione Friuli Venezia Giulia", year="2003")        

    
    with TechnicalSkills():

        Skills("Java", "Python", "Linux", "Spring", "Javascript", "SQL", "Web2py", "Enfocus Switch", "Grails", "OpenNLP")