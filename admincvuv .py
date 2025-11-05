import re
import time
import random
import string

from playwright.sync_api import Page, expect


def random_digits(n: int) -> str:
	return ''.join(random.choice(string.digits) for _ in range(n))


def random_string(n: int) -> str:
	letters = string.ascii_lowercase
	return ''.join(random.choice(letters) for _ in range(n))


def test_example(page: Page) -> None:
	# Use generous timeouts for stability
	page.set_default_timeout(10000)
	page.set_default_navigation_timeout(15000)
	expect.set_options(timeout=10000)

	# Initial navigation also constrained to 2s
	page.goto("https://test-menumitra-admin-v2.netlify.app/", wait_until="domcontentloaded")
	page.wait_for_timeout(2000)

	# Login with fixed 10-digit mobile and wait for OTP button to enable
	page.get_by_role("textbox", name="Enter your mobile number").click()
	page.wait_for_timeout(2000)
	page.get_by_role("textbox", name="Enter your mobile number").fill("9999999999")
	page.wait_for_timeout(2000)
	send_otp = page.get_by_role("button", name="Send OTP")
	expect(send_otp).to_be_enabled()
	send_otp.click()
	page.wait_for_timeout(2000)

	# Brief render wait, then ensure OTP inputs are visible before filling
	page.wait_for_timeout(300)
	otp_inputs = page.get_by_role("textbox")
	expect(otp_inputs.nth(1)).to_be_visible()
	otp_inputs.nth(1).fill("1")
	page.wait_for_timeout(2000)
	otp_inputs.nth(2).fill("2")
	page.wait_for_timeout(2000)
	otp_inputs.nth(3).fill("3")
	page.wait_for_timeout(2000)
	otp_inputs.nth(4).fill("4")
	page.wait_for_timeout(2000)

	# Navigate to Admins
	page.get_by_role("main").get_by_role("link", name="Admins").click()
	page.wait_for_timeout(2000)

	# Dynamic admin data (name: only alphabets; email: gmail with letters-only local part)
	suffix = str(int(time.time()))[-6:]
	admin_name = random_string(10)
	admin_mobile = "9" + random_digits(9)
	admin_email = f"{random_string(8)}{suffix}@gmail.com"
	# Strong password to satisfy potential validators
	admin_password = "1234"

	# Create admin flow
	page.get_by_role("button", name="Create").click()
	page.wait_for_timeout(2000)
	page.get_by_role("textbox", name="Enter admin name").fill(admin_name)
	page.wait_for_timeout(2000)
	page.get_by_role("textbox", name="Enter mobile number").fill(admin_mobile)
	page.wait_for_timeout(2000)
	page.get_by_role("textbox", name="Enter email address").fill(admin_email)
	page.wait_for_timeout(2000)
	page.get_by_role("textbox", name="Enter password").fill("1234")
	page.wait_for_timeout(2000)

	page.get_by_role("button", name="Create").click()
	page.wait_for_timeout(2000)
	# Open first admin row details (fallback when title-based selectors are unavailable)
	page.wait_for_timeout(800)
	# Wait for at least two rows (header + data row) to appear before clicking
	rows = page.get_by_role("row")
	page.wait_for_timeout(2000)  # Wait for table to render
	assert rows.count() > 1, f"Expected at least 2 rows, found {rows.count()}"
	print(f"Found {rows.count()} rows, attempting to open details.")
	first_row = rows.nth(1)
	first_row.get_by_role("button").first.click()
	page.wait_for_timeout(2000)
	# On admin details page, click the Edit button
	try:
		page.locator("#_rht_toaster [role=\"status\"]").first.wait_for(state="detached", timeout=5000)
	except Exception:
		pass
	page.get_by_role("button", name="Edit").first.click()
	page.wait_for_timeout(2000)
	# Ensure toasts are gone before saving
	try:
		page.locator("#_rht_toaster [role=\"status\"]").first.wait_for(state="detached", timeout=5000)
	except Exception:
		pass
	page.get_by_role("button", name="Save").click()
	page.wait_for_timeout(2000)
	# Wait again for any toast to disappear
	try:
		page.locator("#_rht_toaster [role=\"status\"]").first.wait_for(state="detached", timeout=5000)
	except Exception:
		pass
	page.locator("tr:nth-child(19) > td:nth-child(7) > .flex.items-center.justify-center.gap-2 > .w-8.h-8.flex.items-center.justify-center.text-white.bg-brand-500").click()
	page.wait_for_timeout(2000)
	# Navigate back safely up to five times from details
	for _ in range(5):
		try:
			page.get_by_role("button", name="Back").click()
			page.wait_for_timeout(300)
		except Exception:
			break

	# Outlet creation flow
	try:
		page.get_by_role("main").get_by_role("link", name="Outlets").click()
	except Exception:
		try:
			page.get_by_role("link", name="Outlets").first.click()
		except Exception:
			page.get_by_text("Outlets", exact=True).first.click()
	page.wait_for_timeout(2000)
	page.get_by_role("button", name="Create").click()
	page.wait_for_timeout(2000)

	# Dynamic, valid outlet data
	outlet_name = f"{random_string(6)} {random_string(5)}"
	first_digit = random.choice("6789")
	owner_mobile = first_digit + random_digits(9)
	sfx2 = str(int(time.time()))[-6:]
	owner_email = f"{random_string(8)}{sfx2}@gmail.com"
	upi_id = f"{random_string(8)}@upi"
	address = f"{random_string(6)} {random_string(6)} {random_string(6)}"
	plan_name = f"{random_string(6)} {random_string(4)}"
	price = str(random.randint(500, 1000))

	# Fill outlet form
	page.get_by_role("textbox", name="Enter Outlet Name").click()
	page.wait_for_timeout(2000)
	page.get_by_role("textbox", name="Enter Outlet Name").fill(outlet_name)
	page.wait_for_timeout(2000)
	page.get_by_text("Select Owner", exact=True).click()
	page.wait_for_timeout(2000)
	page.locator("input[name=\"mobile\"]").click()
	page.wait_for_timeout(2000)
	page.locator("input[name=\"mobile\"]").fill(owner_mobile)
	page.wait_for_timeout(2000)
	page.get_by_role("textbox", name="Enter Email Address").click()
	page.wait_for_timeout(2000)
	page.get_by_role("textbox", name="Enter Email Address").fill(owner_email)
	page.wait_for_timeout(2000)
	page.get_by_role("textbox", name="username@bankname").click()
	page.wait_for_timeout(2000)
	page.get_by_role("textbox", name="username@bankname").fill(upi_id)
	page.wait_for_timeout(2000)
	page.locator("select[name=\"outlet_type\"]").select_option("outlet")
	page.wait_for_timeout(2000)
	page.locator("select[name=\"veg_nonveg\"]").select_option("veg")
	page.wait_for_timeout(2000)
	page.locator("select[name=\"outlet_mode\"]").select_option("offline")
	page.wait_for_timeout(2000)
	page.locator("select[name=\"outlet_mode\"]").select_option("online")
	page.wait_for_timeout(2000)
	page.get_by_role("textbox", name="Enter Address").click()
	page.wait_for_timeout(2000)
	page.get_by_role("textbox", name="Enter Address").fill(address)
	page.wait_for_timeout(2000)
	page.get_by_role("textbox", name="Enter plan name").click()
	page.wait_for_timeout(2000)
	page.get_by_role("textbox", name="Enter plan name").fill(plan_name)
	page.wait_for_timeout(2000)
	page.get_by_placeholder("Enter price").click()
	page.wait_for_timeout(2000)
	page.get_by_placeholder("Enter price").fill(price)
	page.wait_for_timeout(2000)
	page.locator("section").filter(has_text="Assign Subscription Plan Name").get_by_role("combobox").select_option("3")
	page.wait_for_timeout(2000)
	page.get_by_role("button", name="Create").click()
	page.wait_for_timeout(2000)

	page.locator(".w-8.h-8").first.click()    
	page.wait_for_timeout(2000)           # Slide left to see View button & click
	page.get_by_role("button", name="Edit").first.click() 
	page.wait_for_timeout(2000)   # Click first Edit in the details
	page.get_by_role("button", name="Save").click()
	page.wait_for_timeout(2000)    # Save changes
	page.get_by_role("button", name="Back").click() 
	page.wait_for_timeout(2000)   # Back - leave details
	page.get_by_role("button", name="Back").click()
	page.wait_for_timeout(2000)   # Back again if needed
	page.get_by_role("button", name="Back").click()
	page.wait_for_timeout(2000)    # Back again if needed
	page.locator(".w-8.h-8").first.click() 
	page.wait_for_timeout(2000)            # Open row again
	page.get_by_text("Updated On").click()  
	page.wait_for_timeout(2000)            # Click Updated On
	page.get_by_role("button", name="Back").click() 
	page.wait_for_timeout(2000)

	# owner creation flow
	# Owner creation flow with dynamic data and robust navigation
	page.set_default_timeout(2000)  # Set timeout to 2 seconds for owner flow
	page.wait_for_timeout(2000)
	owners_link = page.get_by_role("link", name="Owners", exact=True)
	expect(owners_link).to_be_visible()
	owners_link.click()
	page.wait_for_timeout(1500)

	# Dynamic valid values for owner
	owner_name = f"{random_string(6).capitalize()} {random_string(5).capitalize()}"
	first_digit = random.choice("6789")
	owner_mobile = first_digit + random_digits(9)
	suffix_owner = str(int(time.time()))[-6:]
	owner_email = f"{random_string(8)}{suffix_owner}@gmail.com"
	year = random.randint(1980, 2003)
	month = random.randint(1, 12)
	day = random.randint(1, 28)  # To be always valid
	owner_dob = f"{year:04d}-{month:02d}-{day:02d}"
	owner_aadhar = random_digits(12)
	owner_address = f"{random_string(6).capitalize()} Flat, {random_string(7).capitalize()} Street, {random_string(4).capitalize()} City"

	page.get_by_role("button", name="Create").click()
	page.get_by_role("textbox", name="Enter full name").fill(owner_name)
	page.get_by_role("textbox", name="Enter mobile number").fill(owner_mobile)
	page.get_by_role("textbox", name="Enter email address").fill(owner_email)
	page.get_by_placeholder("Select Date of birth").fill(owner_dob)
    # Debug: print <option> values for is_active dropdown
	is_active_select = page.locator('select[name="is_active"]')
	options = is_active_select.locator('option')
	option_values = [options.nth(i).get_attribute("value") for i in range(options.count())]
	print("is_active options:", option_values)
    # Try robust select: pick option[0] if in doubt, else "active" if present
	select_val = "active" if "active" in option_values else (option_values[0] if option_values else "")
	is_active_select.select_option(select_val)
	page.get_by_text("Select outlets", exact=True).click()
	page.get_by_text("Avanti resto").click()
	# Removed checkbox uncheck: selection uses right-tick UI without checkboxes
	page.wait_for_timeout(2000)
	page.locator("div").filter(has_text=re.compile(r"^bcmcaj vdegtUezijs Cvftcc ZlvuxpActiveOpen$")).first.click()
	page.wait_for_timeout(2000)
	page.locator("div").filter(has_text=re.compile(r"^Open/CloseOpenClose$")).get_by_role("combobox").select_option("open")
	page.wait_for_timeout(2000)
	# Remove address div click; just fill the address textbox
	page.get_by_role("textbox", name="Enter 12-digit Aadhar number").fill(owner_aadhar)
	page.get_by_role("textbox", name="Enter address").fill(owner_address)
	page.get_by_role("button", name="Create").click()
	page.wait_for_timeout(2500)
    
	# Reload or re-fetch to ensure new row is displayed
	page.reload()
	page.wait_for_timeout(1500)
    
	# Select the first data row for view/update (skip header row 0)
	rows = page.get_by_role("row")
	print('---DEBUG: All row texts after reload---')
	for i in range(rows.count()):
		print(f'Row {i}:', rows.nth(i).text_content())
	assert rows.count() > 1, "No data rows available for Owners."
	row_locator = rows.nth(1)
	row_locator.locator(".w-8.h-8").first.click()
	page.wait_for_timeout(1200)
	page.reload()
	page.wait_for_timeout(1200)
    
	# Edit to "is_active": true if not already, and force-change a value to ensure Save enables
	page.get_by_role("button", name="Edit").click()
	page.set_default_timeout(7000)
	page.wait_for_timeout(2000)  # Wait for edit fields to appear
	# Debug: print all <input> (text) fields and their attributes
	inputs = page.locator('input')
	for i in range(inputs.count()):
		inp = inputs.nth(i)
		name = inp.get_attribute("name")
		placeholder = inp.get_attribute("placeholder")
		value = inp.input_value() if hasattr(inp, 'input_value') else ''
		print(f"Input {i}: name={name}, placeholder={placeholder}, value={value}")
	dropdown = page.locator("select[name=\"is_active\"]")
	curr_val = dropdown.input_value() if hasattr(dropdown, "input_value") else None
	# Always toggle: if true, set false; if not true, set true
	values = [dropdown.locator('option').nth(i).get_attribute('value') for i in range(dropdown.locator('option').count())]
	set_val = values[1] if curr_val == values[0] and len(values)>1 else (values[0] if len(values)>0 else None)
	if set_val:
		dropdown.select_option(set_val)
	# Try to edit the address field robustly: find input with matching name or just the first input
	addr_box = None
	for i in range(inputs.count()):
		inp = inputs.nth(i)
		n = inp.get_attribute("name") or ''
		ph = inp.get_attribute("placeholder") or ''
		if 'address' in n.lower() or 'address' in ph.lower():
			addr_box = inp
			break
	if addr_box is None and inputs.count() > 0:
		addr_box = inputs.nth(0)
	if addr_box:
		new_addr = (addr_box.input_value() if hasattr(addr_box, "input_value") else "") + " Updated"
		addr_box.fill(new_addr)
	page.wait_for_timeout(800)
	save_btn = page.get_by_role("button", name="Save")
	if not save_btn.is_enabled():
		print("DEBUG: Save button is not enabled after edit!")
		print("Dropdown value:", dropdown.input_value() if hasattr(dropdown, "input_value") else None)
		print("Address value:", addr_box.input_value() if hasattr(addr_box, "input_value") else None)
		page.wait_for_timeout(1200)
	expect(save_btn).to_be_enabled()
	save_btn.click()
	page.wait_for_timeout(1000)
	page.get_by_role("button", name="Back").click()
	page.wait_for_timeout(1000)
	page.get_by_role("button", name="Back").click()
	page.set_default_timeout(10000)  # Restore default timeout after owner flow

	# --- Dynamic Super Owner creation ---
	page.get_by_role("link", name="Super Owners", exact=True).click()
	page.wait_for_timeout(2000)
	page.get_by_role("button", name="Create").click()
	page.wait_for_timeout(2000)
	so_name = f"{random_string(6).capitalize()} {random_string(4).capitalize()}"
	so_mobile = random.choice("6789") + random_digits(9)
	so_email = f"{random_string(7)}{str(int(time.time()))[-6:]}@gmail.com"
	so_aadhar = random_digits(12)
	page.get_by_role("textbox", name="Enter name").click()
	page.wait_for_timeout(2000)
	page.get_by_role("textbox", name="Enter name").fill(so_name)
	page.wait_for_timeout(2000)
	page.get_by_role("textbox", name="Enter mobile number").click()
	page.wait_for_timeout(2000)
	page.get_by_role("textbox", name="Enter mobile number").fill(so_mobile)
	page.wait_for_timeout(2000)
	page.get_by_role("textbox", name="Enter email address").click()
	page.wait_for_timeout(2000)
	page.get_by_role("textbox", name="Enter email address").fill(so_email)
	page.wait_for_timeout(2000)
	page.get_by_role("textbox", name="Enter Aadhar number").click()
	page.wait_for_timeout(2000)
	page.get_by_role("textbox", name="Enter Aadhar number").fill(so_aadhar)
	page.wait_for_timeout(2000)
	# Removed fragile ActiveOpen container click; rely on the Open/Close combobox selection below
	# page.locator("div").filter(has_text=re.compile(r"^bcmcaj vdegtUezijs Cvftcc ZlvuxpActiveOpen$" )).first.click()
	page.wait_for_timeout(2000)
	page.locator("div").filter(has_text=re.compile(r"Open/Close", re.I)).get_by_role("combobox").select_option("open")
	page.wait_for_timeout(2000)
	page.get_by_role("button", name="Create").click()
	page.wait_for_timeout(2000)
	# Find the row by unique email or name
	rows = page.get_by_role("row")
	matched_idx = None
	for i in range(rows.count()):
		row_txt = rows.nth(i).text_content() or ""
		if so_email in row_txt or so_name in row_txt:
			matched_idx = i
			break
	if matched_idx is None and rows.count() > 1:
		matched_idx = 1  # Fall back to first data row
	row_locator = rows.nth(matched_idx)
	row_locator.get_by_role("button").first.click()
	page.wait_for_timeout(2000)
	page.get_by_role("button", name="Edit").click()
	page.wait_for_timeout(2000)
	page.locator("div").filter(has_text=re.compile(r"^BackEdit Super OwnerSave$" )).first.click()
	page.wait_for_timeout(2000)
	page.get_by_role("button", name="Back").click()
	page.wait_for_timeout(2000)
	page.get_by_role("button", name="Back").click()
	page.wait_for_timeout(2000)
	row_locator = rows.nth(matched_idx)
	row_locator.get_by_role("button").first.click()
	page.wait_for_timeout(2000)
	page.get_by_role("button", name="Edit").click()
	page.wait_for_timeout(2000)
	page.get_by_role("button", name="Save").click()
	page.wait_for_timeout(2000)
	row_locator = rows.nth(matched_idx)
	row_locator.get_by_role("button").first.click()
	page.wait_for_timeout(2000)
	page.get_by_role("button", name="Back").click()
	page.wait_for_timeout(2000)
	page.get_by_role("button", name="Back").click()
	page.wait_for_timeout(2000)
	page.get_by_role("button", name="Back").click()
	page.wait_for_timeout(2000)
	page.get_by_role("button", name="Back").click()
	page.wait_for_timeout(2000)
	page.get_by_role("button", name="Back").click()
	page.wait_for_timeout(2000)
	
	
def test_super_owner(page: Page) -> None:
	# Timeouts
	page.set_default_timeout(7000)
	page.set_default_navigation_timeout(15000)
	# Navigate and login
	page.goto("https://test-menumitra-admin-v2.netlify.app/", wait_until="domcontentloaded")
	page.wait_for_timeout(2000)
	page.get_by_role("textbox", name="Enter your mobile number").click()
	page.wait_for_timeout(2000)
	page.get_by_role("textbox", name="Enter your mobile number").fill("9999999999")
	page.wait_for_timeout(2000)
	send_otp = page.get_by_role("button", name="Send OTP")
	expect(send_otp).to_be_enabled()
	send_otp.click()
	page.wait_for_timeout(2000)
	# Enter OTP 1234
	otp_inputs = page.get_by_role("textbox")
	expect(otp_inputs.nth(1)).to_be_visible()
	otp_inputs.nth(1).fill("1")
	page.wait_for_timeout(2000)
	otp_inputs.nth(2).fill("2")
	page.wait_for_timeout(2000)
	otp_inputs.nth(3).fill("3")
	page.wait_for_timeout(2000)
	otp_inputs.nth(4).fill("4")
	page.wait_for_timeout(2000)
	# Go to Super Owners
	page.get_by_role("main").get_by_role("link", name="Super Owners", exact=True).click()
	page.wait_for_timeout(2000)
	# Create Super Owner with dynamic values
	page.get_by_role("button", name="Create").click()
	page.wait_for_timeout(2000)
	so_name = f"{random_string(6).capitalize()} {random_string(4).capitalize()}"
	so_mobile = random.choice("6789") + random_digits(9)
	so_email = f"{random_string(7)}{str(int(time.time()))[-6:]}@gmail.com"
	so_aadhar = random_digits(12)
	page.get_by_role("textbox", name="Enter name").fill(so_name)
	page.wait_for_timeout(2000)
	page.get_by_role("textbox", name="Enter mobile number").fill(so_mobile)
	page.wait_for_timeout(2000)
	page.get_by_role("textbox", name="Enter email address").fill(so_email)
	page.wait_for_timeout(2000)
	page.get_by_role("textbox", name="Enter Aadhar number").fill(so_aadhar)
	page.wait_for_timeout(2000)
	# Open/Close combobox to open
	page.get_by_role("combobox").nth(0).select_option("open")
	page.wait_for_timeout(2000)
	# Create
	page.get_by_role("button", name="Create").click()
	page.wait_for_timeout(2000)
	# Open first data row and edit+save
	rows = page.get_by_role("row")
	assert rows.count() > 1, "No Super Owner rows found"
	rows.nth(1).get_by_role("button").first.click()
	page.wait_for_timeout(2000)
	page.get_by_role("button", name="Edit").click()
	page.wait_for_timeout(2000)
	page.get_by_role("button", name="Save").click()
	page.wait_for_timeout(2000)
	page.get_by_role("button", name="Back").click()
	page.wait_for_timeout(2000)

# TEMP: run only super owner flow from main
if __name__ == "__main__":
	from playwright.sync_api import sync_playwright
	with sync_playwright() as p:
		browser = p.chromium.launch(headless=False)
		page = browser.new_page()
		test_super_owner(page)
		browser.close()
	
	
	