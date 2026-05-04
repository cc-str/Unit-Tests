import re

class Validate:

  @staticmethod
  def zip(input):
    if re.match("^[0-9]{5}$", input):
      return True
    return False
  
  @staticmethod
  def minor(age):
    try:
      age = int(age)
      if age > 17:
        return False
      return True
    except Exception as e:
      return False
  
  @staticmethod 
  def email(input_str):
    email_pattern = r"^[a-zA-Z0-9_.+-]+@[a-zA-Z0-9-]+\.[a-zA-Z0-9-.]+$" 
    if isinstance(input_str, str) and re.match(email_pattern, input_str):
      return True
    return False
  
  @staticmethod
  def is_lat(number):
    try:
      val = float(number)
      return val >= -90 and val <= 90
    except (ValueError, TypeError):
      return False
  
  @staticmethod
  def is_lng(number):
    try:
      val = float(number)
      return val >= -180 and val <= 180
    except (ValueError, TypeError):
      return False
  
  @staticmethod
  def is_domain(input):
    if re.match("^[a-zA-Z0-9-]{2,253}\\.[a-zA-Z]{1}[a-zA-Z0-9]{1,}$", input):
      return True
    return False
  
  @staticmethod
  def is_url(input):
    if re.match("^http(s)?:\\/\\/(.*?)\\.[a-z]{2,52}\\/.*$", input):
      return True
    return False
  
  @staticmethod
  def grade(value):
    if value < 60:
      return 'F'
    elif value < 70:
      return 'D'
    elif value < 80:
      return 'C'
    elif value < 90:
      return 'B'
    
    return 'A'
  
  '''
  Typing added to enhance validation
  '''
  @staticmethod
  def sanitize(sql : str) -> str:
    sql = sql.upper().replace("ADMIN", "")
    sql = sql.upper().replace("OR", "")
    sql = sql.upper().replace("COLLATE", "")
    sql = sql.upper().replace("DROP", "")
    sql = sql.upper().replace("AND", "")
    sql = sql.upper().replace("UNION", "")
    sql = sql.replace("/*", "")
    sql = sql.replace("*/", "")
    sql = sql.replace("//", "")
    sql = sql.replace(";", "")
    sql = sql.replace("||", "")
    sql = sql.replace("&&", "")
    sql = sql.replace("--", "")
    sql = sql.replace("#", "")
    sql = sql.replace("=", "")
    sql = sql.replace("!=", "")
    sql = sql.replace("<>", "")

    return sql

  @staticmethod
  def strip_null(input : str) -> str:
    input = input.replace("None", "")

    return input

  '''
  TODO: Implement IP validation. Consider white-list, regex.
  '''
  @staticmethod
  def ip(input_str) -> bool:
      ipv4_pattern = r"^(?:25[0-5]|2[0-4][0-9]|[01]?[0-9][0-9]?)\.(?:25[0-5]|2[0-4][0-9]|[01]?[0-9][0-9]?)\.(?:25[0-5]|2[0-4][0-9]|[01]?[0-9][0-9]?)\.(?:25[0-5]|2[0-4][0-9]|[01]?[0-9][0-9]?)$"
      if isinstance(input_str, str) and re.match(ipv4_pattern, input_str):
          return True
      return False
  
  '''
  TODO: Implement MAC address validation. Consider white-list, regex.

  allow : - and whitespaces
  '''
  @staticmethod
  def mac(input_str) -> bool:
      mac_pattern = r"^(?:[0-9A-Fa-f]{2}[:\-\s]){5}[0-9A-Fa-f]{2}$|^[0-9A-Fa-f]{12}$"
      if isinstance(input_str, str) and re.match(mac_pattern, input_str):
        return True
      return False
  
  '''
  TODO: Implement md5 validation. Consider white-list, regex.
  '''
  @staticmethod
  def md5(input_str) -> bool:
      # Matches exactly 32 hex characters
      md5_pattern = r"^[0-9a-fA-F]{32}$"
      if isinstance(input_str, str) and re.match(md5_pattern, input_str):
          return True
      return False
