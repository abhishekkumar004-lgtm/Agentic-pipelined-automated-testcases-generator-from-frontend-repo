"""
General Login Template
Reusable login functionality that can be referenced by all test modules
"""

LOGIN_PAGE_TEMPLATE = """
def func_login(self,
               loginUsername,
               loginPassword,
               logInButtonDataButtonForKeyValue='login-button',
               logInButtonDataButtonTextKeyValue='Securely Login'):
    '''
    Generic login function for authentication

    Args:
        loginUsername: Username for login
        loginPassword: Password for login
        logInButtonDataButtonForKeyValue: Button identifier (default: 'login-button')
        logInButtonDataButtonTextKeyValue: Button text (default: 'Securely Login')
    '''
    global find, clk, scroll, wait, attr, inp, btn, waitUntilNot
    cf = CommonFunction(self.driver, self.wait)
    inp = Input(self.driver, self.wait)
    btn = DataButtonFor(self.driver, self.wait)
    find = cf.find_element
    clk = cf.click_argument
    scroll = cf.scroll
    wait = cf.web_driver_wait
    waitUntilNot = cf.wait_until_not_loading
    attr = cf.get_attribute

    # Verify login page elements
    assert find(data_header_text('Log In')).is_displayed()

    # Enter username
    inp.func_data_input_name(
        dataInputNameKeyValue='username',
        placeholderKeyValue='Enter your Username/Email',
        dataFormLabelKeyValue='Username/Email',
        mandatoryFieldLabel=False,
        typeAttributeKeyValue='text',
        fieldDataToPass=loginUsername,
        validationCase='alphanumeric',
        inputFieldVisibility=True,
        inputFieldWithLabel=True,
        inputFieldWithHint=False,
        fieldEnabled=True,
        inputFieldWithFieldIcon=False,
        inputFieldWithHelpIcon=False,
        charLengthValidationCheck=False
    )

    # Enter password
    inp.func_data_input_name(
        dataInputNameKeyValue='password',
        placeholderKeyValue='Enter your Password',
        dataFormLabelKeyValue='Password',
        mandatoryFieldLabel=False,
        typeAttributeKeyValue='password',
        fieldDataToPass=loginPassword,
        validationCase='alphanumeric',
        inputFieldVisibility=True,
        inputFieldWithLabel=True,
        inputFieldWithHint=False,
        fieldEnabled=True,
        inputFieldWithFieldIcon=False,
        inputFieldWithHelpIcon=False,
        charLengthValidationCheck=False
    )

    # Click login button
    btn.func_data_button_for(
        dataButtonForKeyValue=logInButtonDataButtonForKeyValue,
        buttonVisibility=True,
        buttonEnability=True,
        buttonClickability=True,
        iconAvailabilty=False,
        buttonTextAvailability=True,
        dataBadgeValue=False,
        dataButtonTextKeyValue=logInButtonDataButtonTextKeyValue
    )

    # Handle OTP if present (optional - wait for 10 seconds)
    otpFieldLastDigit = placeholder(idValue='otp-field', xPathSuffix='/descendant::input[6]')
    try:
        wait(10, otpFieldLastDigit)
        scroll(otpFieldLastDigit)
        if attr(otpFieldLastDigit, 'value') == '':
            time.sleep(10)
            btn.func_data_button_for(
                dataButtonForKeyValue='verify-and-proceed',
                buttonVisibility=True,
                buttonEnability=True,
                buttonClickability=True,
                iconAvailabilty=False,
                buttonTextAvailability=True,
                dataBadgeValue=False,
                dataButtonTextKeyValue='Verify and Proceed'
            )
    except:
        # No OTP field, continue
        pass

    # Wait for dashboard/home page to load
    waitUntilNot()
"""

# Component usage examples for common operations
COMPONENT_EXAMPLES = {
    "button_click": """
btn.func_data_button_for(
    dataButtonForKeyValue='button-identifier',
    buttonVisibility=True,
    buttonEnability=True,
    buttonClickability=True,
    iconAvailabilty=False,
    buttonTextAvailability=True,
    dataBadgeValue=False,
    dataButtonTextKeyValue='Button Text'
)
""",

    "input_text": """
inp.func_data_input_name(
    dataInputNameKeyValue='field-name',
    placeholderKeyValue='Enter value',
    dataFormLabelKeyValue='Field Label',
    mandatoryFieldLabel=False,
    typeAttributeKeyValue='text',
    fieldDataToPass=value_to_enter,
    validationCase='alphanumeric',
    inputFieldVisibility=True,
    inputFieldWithLabel=True,
    inputFieldWithHint=False,
    fieldEnabled=True,
    inputFieldWithFieldIcon=False,
    inputFieldWithHelpIcon=False,
    charLengthValidationCheck=False
)
""",

    "dropdown_select": """
dropdown = DataDropdown(self.driver, self.wait)
dropdown.func_data_dropdown(
    dataDropdownKeyValue='dropdown-name',
    dropdownVisibility=True,
    dropdownEnability=True,
    dropdownClickability=True,
    optionToSelect='Option Value'
)
""",

    "toast_message": """
toast = DataToast(self.driver, self.wait)
toast.func_data_toast(
    toastType='success',  # success, error, warning, info
    toastMessage='Expected message text',
    toastVisibility=True
)
""",

    "date_picker": """
datePicker = DataDatePicker(self.driver, self.wait)
datePicker.func_select_date(
    datePickerKeyValue='date-field',
    dateToSelect='2025-01-15'
)
""",

    "checkbox": """
checkbox = Checkbox(self.driver, self.wait)
checkbox.func_checkbox(
    checkboxKeyValue='checkbox-name',
    checkboxVisibility=True,
    checkboxEnability=True,
    checkboxClickability=True,
    shouldBeChecked=True
)
""",

    "modal": """
modal = Modal(self.driver, self.wait)
modal.func_modal(
    modalVisibility=True,
    modalTitle='Modal Title',
    modalBodyText='Modal content text'
)
""",

    "upload_csv": """
csvUpload = DataCsvUpload(self.driver, self.wait)
csvUpload.func_upload_csv(
    uploadButtonKeyValue='upload-button',
    filePath='/path/to/file.csv',
    uploadSuccess=True
)
"""
}

# XPath builder examples
XPATH_EXAMPLES = {
    "data_button_for": "data_button_for('button-identifier')",
    "data_input_name": "data_input_name('input-field-name')",
    "data_header_text": "data_header_text('Header Text')",
    "data_description_text": "data_description_text('Description')",
    "placeholder": "placeholder(idValue='field-id')",
    "normalize_space_text": "normalize_space_text('Text content')",
    "data_form_label": "data_form_label('Label Text')",
    "data_dropdown": "data_dropdown('dropdown-name')",
    "data_toast": "data_toast(toastType='success')",
    "data_icon": "data_icon('icon-name')"
}

# Common function patterns
COMMON_FUNCTIONS = {
    "find_element": "find(xpath)",
    "click": "clk(element)",
    "scroll": "scroll(element)",
    "wait": "wait(seconds, element)",
    "get_attribute": "attr(element, 'attribute-name')",
    "wait_clickable": "waitUntilClickable(element)",
    "wait_not_loading": "waitUntilNot()"
}
