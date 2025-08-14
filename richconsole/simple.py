from . import _Document, _ListParagraph, _Paragraph, _Section, _TagsParagraph

class Resume(_Document):    

    _width = 120


class _SimpleSection(_Section):

    _justify = "left"
    _padding = (0, 1, 0, 1)

class _ContactParagraph(_Paragraph):
    pass


class ContactInfo(_SimpleSection):  
    _label = None
    _margin = (0,1)


class Email(_ContactParagraph):
    _label = ":email:"


class City(_ContactParagraph):
    _label = ":world_map:"


class Author(_ContactParagraph):
    _justify = "center"
    _template = "[bold yellow underline italic]{self.contents[0]}[/]"


class JobTitle(_ContactParagraph):
    _justify = "center"
    _template = "[bold gray]{self.contents[0]}[/]"


class Statement(_ContactParagraph):
    _padding = (1, 0, 0, 0)
    _justify = "full"
    _template ="[dim]{self.contents[0]}[/]\n"


class Github(_ContactParagraph):
    _label = "@"


class LinkedIn(_ContactParagraph):
    _label = "@"


class AreasOfExpertise(_SimpleSection):
    _padding = 1

    _label = "Areas of expertise"


class Areas(_TagsParagraph):
    _label = None


class WorkExperience(_SimpleSection):
    _padding = 0

    _label = "Work Experience"


class _ExperienceParagraph(_Paragraph):
    pass


class Position(_ExperienceParagraph):
    _padding = (1, 1, 0, 1)
    _template = "[bold]{self.contents[0]}[/]"


class Employer(_ExperienceParagraph):
    _padding = (0, 1)
    _label = None
    _template = "{self.contents[0]} \t\t\t[dim]{since}-{to}, {where}[/]"


class Achievements(_ListParagraph):
    _padding = (0, 1, 0, 2)
    _label = "Achievements"


class Education(_SimpleSection):
    _padding = 0
    _margin = (1,0)

    _label = "Education"


class Degree(_Paragraph):
    _padding = (0, 1)
    _label = "Degree"
    _template = "{self._label}: {self.contents[0]} \t\t\t[dim]{institute}, {year}[/]"


class Course(_Paragraph):
    _padding = (0, 1)
    _label = "Course"
    _template = "{self._label}: {self.contents[0]} \t\t\t[dim]{institute}, {year}[/]"

class TechnicalSkills(_SimpleSection):
    _padding = 1
    _margin = (1,0)

    _label = "Technical Skills"


class Skills(_TagsParagraph):
    _label = None
