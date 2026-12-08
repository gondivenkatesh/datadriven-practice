def parse_address(address):
  parts = address.split(",")
  street = parts[0].strip()
  city =   parts[1].strip()
  state_zip = parts[2].strip().split()
  state = state_zip[0]
  zip = state_zip[1]
  return {"street":street,"city":city,"state":state,"zip":zip}
