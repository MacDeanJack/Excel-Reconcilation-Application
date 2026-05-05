
import pandas as pd


def reconcile_excel(input_file, output_file):
    # Read the Excel file into a DataFrame
    df = pd.read_excel(input_file)

    # The first column is assumed to be Debit
    debit_col = df.columns[0]

    # The second column is assumed to be Credit
    credit_col = df.columns[1]

    # Read debit values, remove blanks, and convert to list
    debits = df[debit_col].dropna().tolist()

    # Read credit values, remove blanks, and convert to list
    credits = df[credit_col].dropna().tolist()

    # This list will store all matched transactions
    matched = []

    # This list will store credits that were not found in debit
    unmatched_credits = []

    # Make a copy of debit list.
    # We remove matched debits from here so one debit cannot be used twice.
    available_debits = debits.copy()

    # Loop through each credit one by one
    for credit in credits:
        found = False

        # Check the current credit against each available debit
        for debit in available_debits:

            # Compare both values rounded to 2 decimal places
            # This helps avoid small decimal issues
            if round(float(credit), 2) == round(float(debit), 2):

                # If match is found, save it
                matched.append({
                    "Credit": credit,
                    "Matched Debit": debit,
                    "Status": "Matched"
                })

                # Remove the matched debit so it cannot be reused
                available_debits.remove(debit)

                found = True

                # Stop searching for this credit and move to next credit
                break

        # If no matching debit was found for this credit
        if not found:
            unmatched_credits.append({
                "Credit": credit,
                "Matched Debit": "",
                "Status": "Credit Not Found In Debit"
            })

    # Any debit left here was not matched by any credit
    unmatched_debits = []

    for debit in available_debits:
        unmatched_debits.append({
            "Credit": "",
            "Matched Debit": debit,
            "Status": "Debit Left Unmatched"
        })

    # Combine everything into one final result
    result = pd.DataFrame(
        matched + unmatched_credits + unmatched_debits
    )

    # Save the result to a new Excel file
    result.to_excel(output_file, index=False)

    print(f"Done ✅ Reconciliation saved to: {output_file}")


# Example usage
reconcile_excel(
    "input.xlsx",
    "reconciliation_result.xlsx"
)