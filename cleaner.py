def clean_heartrate_data(single_line_content):
    cleaned_data = []
    for e in single_line_content:
        e = e.strip()
        if e and e != "NO DATA":
            cleaned_data.append(int(e))
    return cleaned_data