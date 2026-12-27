

import csv

import re

from datetime import datetime

from pathlib import Path



import pandas as pd





# ============================================================

# 1. PROJECT CONFIGURATION

# ============================================================



BASE_DIR = Path(__file__).resolve().parent

DATA_DIR = BASE_DIR / "data"

OUT_DIR = BASE_DIR / "out"



OUT_DIR.mkdir(exist_ok=True)





# ============================================================

# 2. EXPECTED HEADERS

# ============================================================



EXPECTED_HEADERS = {

    "web": [

        "order_id", "order_date", "sku", "qty",

        "unit_price_inr", "discount_inr", "city", "pay_mode"

    ],

    "app": [

        "OrderID", "OrderDate", "SKU", "Qty",

        "UnitPrice", "Discount", "City", "PayMode"

    ],

    "mkt": [

        "order_ref", "order_dt", "sku", "units",

        "price_inr", "disc_inr", "city", "payment"

    ]

}



# Alternative marketplace header used only in what-if analysis.

MKT_ALIAS_HEADER = [

    "order_ref", "order_dt", "sku", "units",

    "price_inr", "promo_inr", "city", "payment"

]





# ============================================================

# 3. COLUMN MAPPING

# ============================================================



COLUMN_MAPPING = {

    "web": {

        "order_id": "order_id",

        "order_date": "order_date",

        "sku": "sku",

        "qty": "qty",

        "unit_price_inr": "unit_price_inr",

        "discount_inr": "discount_inr",

        "city": "city",

        "pay_mode": "pay_mode"

    },

    "app": {

        "OrderID": "order_id",

        "OrderDate": "order_date",

        "SKU": "sku",

        "Qty": "qty",

        "UnitPrice": "unit_price_inr",

        "Discount": "discount_inr",

        "City": "city",

        "PayMode": "pay_mode"

    },

    "mkt": {

        "order_ref": "order_id",

        "order_dt": "order_date",

        "sku": "sku",

        "units": "qty",

        "price_inr": "unit_price_inr",

        "disc_inr": "discount_inr",

        "city": "city",

        "payment": "pay_mode"

    }

}





# ============================================================

# 4. REJECTION REASONS AND DATE FORMATS

# ============================================================



REASONS = [

    "HEADER_MISMATCH",

    "MISSING_KEY",

    "TEST_ORDER",

    "BAD_DATE",

    "BAD_MONEY",

    "BAD_QTY",

    "DUPLICATE"

]



DATE_FORMATS = {

    "web": "%Y-%m-%d",

    "app": "%d/%m/%Y",

    "mkt": "%d-%b-%Y"

}





# ============================================================

# 5. DISCOVER WEEKLY FILES

# ============================================================



def get_weekly_files():



    weekly_files = []



    if not DATA_DIR.is_dir():

        raise FileNotFoundError(

            f"Data folder not found: {DATA_DIR}"

        )



    for file_path in DATA_DIR.glob("*_w??.csv"):



        match = re.fullmatch(

            r"(web|app|mkt)_w(\d{2})\.csv",

            file_path.name

        )



        if match:



            source = match.group(1)

            week = int(match.group(2))



            weekly_files.append({

                "path": file_path,

                "source": source,

                "week": week

            })



    source_order = {

        "web": 1,

        "app": 2,

        "mkt": 3

    }



    weekly_files.sort(

        key=lambda item: (

            item["week"],

            source_order[item["source"]]

        )

    )



    if len(weekly_files) != 18:

        raise ValueError(

            f"Expected 18 weekly CSV files, "

            f"but found {len(weekly_files)}."

        )



    return weekly_files





# ============================================================

# 6. READ CSV FILES AS TEXT

# ============================================================



def read_csv_file(file_path):



    with open(

        file_path,

        mode="r",

        encoding="utf-8",

        newline=""

    ) as file:



        reader = csv.reader(file)



        header = next(reader, None)

        rows = list(reader)



    return header, rows





# ============================================================

# 7. HEADER VALIDATION

# ============================================================



def validate_header(source, actual_header):



    return actual_header == EXPECTED_HEADERS[source]





# ============================================================

# 8. SKU NORMALIZATION

# ============================================================



def normalize_sku(value):



    sku = value.strip().upper()



    match = re.fullmatch(r"S(\d+)", sku)



    if match:

        return "S" + match.group(1).zfill(4)



    return sku





# ============================================================

# 9. DATE VALIDATION

# ============================================================



def validate_date(value, source):



    try:



        parsed_date = datetime.strptime(

            value.strip(),

            DATE_FORMATS[source]

        )



        return parsed_date.strftime("%Y-%m-%d")



    except ValueError:



        return None





# ============================================================

# 10. MONEY VALIDATION

# ============================================================



def parse_money(value, is_price=False):



    cleaned = (

        value.strip()

        .replace("INR", "")

        .replace("₹", "")

        .replace(",", "")

        .strip()

    )



    # Blank discount means zero.

    if cleaned == "" and not is_price:

        return 0.0



    # Accept plain signed or decimal numbers.

    if not re.fullmatch(

        r"[+-]?(?:\d+(?:\.\d*)?|\.\d+)",

        cleaned

    ):

        return None



    amount = float(cleaned)



    # Price must be greater than zero and below INR 500,000.

    if is_price and (amount <= 0 or amount >= 500000):

        return None



    return amount





# ============================================================

# 11. QUANTITY VALIDATION

# ============================================================



def validate_quantity(value):



    value = value.strip()



    if not re.fullmatch(r"\d+", value):

        return None



    quantity = int(value)



    if quantity < 1:

        return None



    return quantity





# ============================================================

# 12. LOAD CITY REFERENCE

# ============================================================



def load_city_map():



    city_file = DATA_DIR / "city_map.csv"



    city_df = pd.read_csv(

        city_file,

        dtype=str,

        keep_default_na=False,

        encoding="utf-8"

    )



    city_mapping = {}



    for _, row in city_df.iterrows():



        written_as = row["written_as"].strip().lower()

        standard_city = row["city"].strip()



        city_mapping[written_as] = standard_city



    return city_mapping





# ============================================================

# 13. CITY NORMALIZATION

# ============================================================



def normalize_city(value, city_mapping):



    city = value.strip().lower()



    if city == "":

        return "Unknown"



    return city_mapping.get(city, "Unknown")





# ============================================================

# 14. MAIN PROCESSING FUNCTION

# ============================================================



def process_sales_files(

    alias_mkt_header=False,

    write_outputs=True,

    show_details=True

):



    city_mapping = load_city_map()

    weekly_files = get_weekly_files()



    clean_rows = []

    rejection_counts = {}

    reconciliation_rows = []



    # Duplicate key: source + normalized order ID + normalized SKU.

    # Only previously kept rows enter this set.

    seen_keys = set()



    # App Week 2 kept keys for resend analysis.

    app_week2_keys = set()



    app_resend_rows = 0

    app_resend_net = 0.0



    if show_details:



        print("\nWEEKLY FILE VALIDATION")

        print("=" * 65)

        print("Total weekly files found:", len(weekly_files))



    # --------------------------------------------------------

    # PROCESS FILES IN ASSIGNMENT ORDER

    # --------------------------------------------------------



    for item in weekly_files:



        file_path = item["path"]

        source = item["source"]

        week = item["week"]



        actual_header, raw_rows = read_csv_file(file_path)



        received = len(raw_rows)

        kept = 0



        header_valid = validate_header(

            source,

            actual_header

        )



        # Accept alternative header only in what-if mode.

        alias_header_used = (

            alias_mkt_header

            and source == "mkt"

            and actual_header == MKT_ALIAS_HEADER

        )



        if alias_header_used:

            header_valid = True



        if show_details:



            status = (

                "HEADER OK"

                if header_valid

                else "HEADER_MISMATCH"

            )



            print(

                f"{file_path.name:15} | "

                f"Rows: {received:6} | {status}"

            )



        # ----------------------------------------------------

        # RULE 1: HEADER_MISMATCH

        # ----------------------------------------------------



        if not header_valid:



            rejected = received



            if rejected > 0:



                rejection_key = (

                    source,

                    week,

                    "HEADER_MISMATCH"

                )



                rejection_counts[rejection_key] = (

                    rejection_counts.get(rejection_key, 0)

                    + rejected

                )



            reconciliation_rows.append({

                "source": source,

                "week": week,

                "received": received,

                "kept": 0,

                "rejected": rejected

            })



            continue



        # Build column positions.

        column_positions = {

            column: index

            for index, column in enumerate(actual_header)

        }



        # Use alternative promo_inr mapping only in what-if mode.

        column_mapping = COLUMN_MAPPING[source].copy()



        if alias_header_used:

            # The file contains promo_inr instead of the standard disc_inr.
            # Replace the source-column key while preserving the canonical field.
            column_mapping.pop("disc_inr", None)
            column_mapping["promo_inr"] = "discount_inr"



        # ----------------------------------------------------

        # PROCESS EACH ROW

        # ----------------------------------------------------



        for raw_row in raw_rows:



            reason = None

            values = {}



            for original_name, canonical_name in (

                column_mapping.items()

            ):



                position = column_positions[original_name]



                values[canonical_name] = (

                    raw_row[position].strip()

                    if position < len(raw_row)

                    else ""

                )



            # Normalize keys.

            order_id = values["order_id"].strip().upper()

            original_sku = values["sku"].strip()

            sku = normalize_sku(original_sku)



            # ------------------------------------------------

            # RULE 2: MISSING_KEY

            # ------------------------------------------------



            if not order_id or not original_sku:



                reason = "MISSING_KEY"



            # ------------------------------------------------

            # RULE 3: TEST_ORDER

            # ------------------------------------------------



            elif "TEST" in order_id:



                reason = "TEST_ORDER"



            # ------------------------------------------------

            # RULE 4: BAD_DATE

            # ------------------------------------------------



            if reason is None:



                order_date = validate_date(

                    values["order_date"],

                    source

                )



                if order_date is None:

                    reason = "BAD_DATE"



            # ------------------------------------------------

            # RULE 5: BAD_MONEY

            # ------------------------------------------------



            if reason is None:



                unit_price = parse_money(

                    values["unit_price_inr"],

                    is_price=True

                )



                discount = parse_money(

                    values["discount_inr"]

                )



                if unit_price is None or discount is None:

                    reason = "BAD_MONEY"



            # ------------------------------------------------

            # RULE 6: BAD_QTY

            # ------------------------------------------------



            if reason is None:



                qty = validate_quantity(values["qty"])



                if qty is None:

                    reason = "BAD_QTY"



            # ------------------------------------------------

            # RULE 7: DUPLICATE

            # ------------------------------------------------



            duplicate_key = (

                source,

                order_id,

                sku

            )



            if reason is None and duplicate_key in seen_keys:



                reason = "DUPLICATE"



                # App Week 3 resend:

                # Count only rows whose matching key was kept

                # in App Week 2.

                if (

                    source == "app"

                    and week == 3

                    and duplicate_key in app_week2_keys

                ):



                    app_resend_rows += 1



                    resend_gross = qty * unit_price

                    resend_net = resend_gross - discount



                    app_resend_net += resend_net



            # ------------------------------------------------

            # RECORD REJECTION

            # ------------------------------------------------



            if reason is not None:



                rejection_key = (

                    source,

                    week,

                    reason

                )



                rejection_counts[rejection_key] = (

                    rejection_counts.get(rejection_key, 0) + 1

                )



                continue



            # ------------------------------------------------

            # KEEP VALID ROW

            # ------------------------------------------------



            seen_keys.add(duplicate_key)



            # Track successfully kept App Week 2 keys.

            if source == "app" and week == 2:

                app_week2_keys.add(duplicate_key)



            gross = qty * unit_price

            net = gross - discount



            clean_rows.append({



                "source": source,

                "week": week,

                "order_id": order_id,

                "order_date": order_date,

                "sku": sku,

                "qty": qty,

                "unit_price_inr": unit_price,

                "discount_inr": discount,

                "gross_inr": gross,

                "net_inr": net,

                "city": normalize_city(

                    values["city"],

                    city_mapping

                ),

                "pay_mode": values["pay_mode"].strip()



            })



            kept += 1



        # ----------------------------------------------------

        # WEEKLY RECONCILIATION

        # ----------------------------------------------------



        rejected = received - kept



        if received != kept + rejected:



            raise ValueError(

                f"Reconciliation failed for "

                f"{source}, week {week}"

            )



        reconciliation_rows.append({



            "source": source,

            "week": week,

            "received": received,

            "kept": kept,

            "rejected": rejected



        })



    if show_details:

        print("=" * 65)



    # ========================================================

    # 15. CREATE DATAFRAMES

    # ========================================================



    clean_columns = [

        "source",

        "week",

        "order_id",

        "order_date",

        "sku",

        "qty",

        "unit_price_inr",

        "discount_inr",

        "gross_inr",

        "net_inr",

        "city",

        "pay_mode"

    ]



    clean_df = pd.DataFrame(

        clean_rows,

        columns=clean_columns

    )



    reconciliation_df = pd.DataFrame(

        reconciliation_rows,

        columns=[

            "source",

            "week",

            "received",

            "kept",

            "rejected"

        ]

    )



    # ========================================================

    # 16. CREATE REJECTION REPORT

    # ========================================================



    source_order = {

        "web": 1,

        "app": 2,

        "mkt": 3

    }



    reason_order = {

        reason: index

        for index, reason in enumerate(REASONS)

    }



    sorted_rejections = sorted(

        rejection_counts.items(),

        key=lambda item: (

            item[0][1],

            source_order[item[0][0]],

            reason_order[item[0][2]]

        )

    )



    rejection_rows = []



    for (source, week, reason), count in sorted_rejections:



        rejection_rows.append({

            "source": source,

            "week": week,

            "reason": reason,

            "rows": count

        })



    rejection_df = pd.DataFrame(

        rejection_rows,

        columns=[

            "source",

            "week",

            "reason",

            "rows"

        ]

    )



    # ========================================================

    # 17. VALIDATE RECONCILIATION

    # ========================================================



    for _, row in reconciliation_df.iterrows():



        if row["received"] != row["kept"] + row["rejected"]:



            raise ValueError(

                f"Reconciliation failed for "

                f"{row['source']}, week {row['week']}"

            )



    total_received = int(

        reconciliation_df["received"].sum()

    )



    total_kept = int(

        reconciliation_df["kept"].sum()

    )



    total_rejected = int(

        reconciliation_df["rejected"].sum()

    )



    if total_received != total_kept + total_rejected:

        raise ValueError("Overall reconciliation failed.")



    # ========================================================

    # 18. WRITE OFFICIAL OUTPUT FILES

    # ========================================================



    if write_outputs:



        clean_df.to_csv(

            OUT_DIR / "clean_sales.csv",

            index=False,

            encoding="utf-8"

        )



        rejection_df.to_csv(

            OUT_DIR / "rejection_report.csv",

            index=False,

            encoding="utf-8"

        )



        reconciliation_df.to_csv(

            OUT_DIR / "reconciliation.csv",

            index=False,

            encoding="utf-8"

        )



    # ========================================================

    # 19. SOURCE-LEVEL MARKETPLACE METRICS

    # ========================================================



    mkt_df = clean_df[

        clean_df["source"] == "mkt"

    ]



    mkt_kept_rows = len(mkt_df)

    mkt_net = float(mkt_df["net_inr"].sum())



    # ========================================================

    # 20. PRINT MAIN SUMMARY

    # ========================================================



    if show_details:



        print("\nSALES PIPELINE SUMMARY")

        print("=" * 50)



        print("Total received :", total_received)

        print("Total kept     :", total_kept)

        print("Total rejected :", total_rejected)



        print("=" * 50)



        print(

            "Reconciliation check:",

            total_received == total_kept + total_rejected

        )



        print("\nOUTPUT FILES")



        if write_outputs:

            print(OUT_DIR / "clean_sales.csv")

            print(OUT_DIR / "rejection_report.csv")

            print(OUT_DIR / "reconciliation.csv")



    # ========================================================

    # 21. RETURN RESULTS FOR SPECIAL CALCULATIONS

    # ========================================================



    return {



        "total_received": total_received,

        "total_kept": total_kept,

        "total_rejected": total_rejected,



        "app_resend_rows": app_resend_rows,

        "app_resend_net": round(app_resend_net),



        "mkt_kept_rows": mkt_kept_rows,

        "mkt_net": mkt_net



    }





# ============================================================

# 22. MAIN EXECUTION

# ============================================================



if __name__ == "__main__":



    print("Croma Capstone pipeline started.")

    print("Project folder:", BASE_DIR)

    print("Data folder:", DATA_DIR)

    print("Output folder:", OUT_DIR)



    # --------------------------------------------------------

    # MAIN OFFICIAL PIPELINE

    # --------------------------------------------------------



    main_result = process_sales_files(

        alias_mkt_header=False,

        write_outputs=True,

        show_details=True

    )



    # --------------------------------------------------------

    # MARKETPLACE ALIAS WHAT-IF

    # --------------------------------------------------------



    whatif_result = process_sales_files(

        alias_mkt_header=True,

        write_outputs=False,

        show_details=False

    )



    extra_mkt_rows = (

        whatif_result["mkt_kept_rows"]

        - main_result["mkt_kept_rows"]

    )



    extra_mkt_net = round(

        whatif_result["mkt_net"]

        - main_result["mkt_net"]

    )



    # ========================================================

    # 23. SPECIAL ANALYSIS RESULTS

    # ========================================================



    print("\nAPP RESEND ANALYSIS")

    print("=" * 50)



    print(

        "App resend rows:",

        main_result["app_resend_rows"]

    )



    print(

        "App resend net INR:",

        main_result["app_resend_net"]

    )



    print("\nMARKETPLACE ALIAS WHAT-IF")

    print("=" * 50)



    print(

        "Additional kept rows:",

        extra_mkt_rows

    )



    print(

        "Additional net INR:",

        extra_mkt_net

    )



    print("\nCroma pipeline completed successfully.")
