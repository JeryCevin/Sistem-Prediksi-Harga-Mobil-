import joblib
import pandas as pd
from django.shortcuts import render
from django.views.decorators.csrf import csrf_exempt

# Muat model dan encoder
model, le_model, le_trans, le_fuel = joblib.load("prediction/rf1_model_with_encoders.pkl")

# Load dataset untuk dropdown dan validasi
df = pd.read_csv("prediction/bmw.csv")
df["model"] = df["model"].str.strip()
df["fuelType"] = df["fuelType"].str.strip()
df["transmission"] = df["transmission"].str.strip()

@csrf_exempt
def predict_price(request):
    context = {
        "model_choices": sorted(df["model"].dropna().unique()),
        "fuel_choices": sorted(df["fuelType"].dropna().unique()),
        "trans_choices": sorted(df["transmission"].dropna().unique()),
    }

    if request.method == "POST":
        try:
            model_input = request.POST["model"].strip()
            year = int(request.POST["year"])
            mileage = int(request.POST["mileage"])
            fuel = request.POST["fuel"].strip()
            trans = request.POST["trans"].strip()
            tax = int(request.POST["tax"])
            mpg = float(request.POST["mpg"])

            # Simpan spesifikasi input untuk ditampilkan
            context["specs"] = {
                "Model": model_input,
                "Tahun Produksi": year,
                "Transmisi": trans,
                "Tipe Bahan Bakar": fuel,
                "Jarak Tempuh": f"{mileage:,} mil",
                "Pajak Tahunan": f"£{tax}",
                "MPG": f"{mpg} mil/galon"
            }

            # Siapkan input untuk model
            input_data = pd.DataFrame([{
                "model": model_input,
                "year": year,
                "transmission": trans,
                "mileage": mileage,
                "fuelType": fuel,
                "tax": tax,
                "mpg": mpg
            }])

            # Bersihkan dan transformasi
            input_data["model"] = le_model.transform(input_data["model"].str.strip())
            input_data["fuelType"] = le_fuel.transform(input_data["fuelType"].str.strip())
            input_data["transmission"] = le_trans.transform(input_data["transmission"].str.strip())

            # Prediksi harga
            prediction = model.predict(input_data)[0]
            context["prediction"] = f"£{prediction:,.2f}"

            # Cek kecocokan dengan harga asli di CSV
            matched_row = df[
    (df["model"].str.strip().str.lower() == model_input.strip().lower()) &
    (df["year"] == year) &
    (df["transmission"].str.strip().str.lower() == trans.strip().lower()) &
    (df["fuelType"].str.strip().str.lower() == fuel.strip().lower()) &
    (df["tax"] == tax) &
    (df["mileage"].between(mileage - 50, mileage + 50)) &
    (df["mpg"].between(mpg - 0.5, mpg + 0.5))
]

            

            if not matched_row.empty:
                context["harga_asli"] = f"£{matched_row.iloc[0]['price']:,.2f}"
            else:
                context["harga_asli"] = "Tidak ditemukan di dataset (kemungkinan tidak identik 100%)"

        except Exception as e:
            context["error"] = f"Terjadi kesalahan: {e}"

    return render(request, "prediction/form.html", context)
