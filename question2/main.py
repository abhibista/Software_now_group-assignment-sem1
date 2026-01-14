import glob
import os

import pandas as pd


def create_file(value, path):
    
    directory = os.path.dirname(path)
    if directory and not os.path.exists(directory):
        os.makedirs(directory)
        print(f"directory created at {directory}")

    with open(path, "w") as file:
        file.write(value)
        print("File created.!")


def ses_avg(df):
   

    maps = {
        "Summer": ["December", "January", "February"],
        "Autumn": ["March", "April", "May"],
        "Winter": ["June", "July", "August"],
        "Spring": ["September", "October", "November"],
    }
    season_avgs = {}
    for season, months in maps.items():
        season_avgs[season] = (
            df[months].mean().mean()
        )  
    
    result = f"Summer: {round(season_avgs['Summer'], 2)}°C\nAutumn: {round(season_avgs['Autumn'], 2)}°C\nWinter: {round(season_avgs['Winter'], 2)}°C\nSpring: {round(season_avgs['Spring'], 2)}°C\n"
    create_file(str(result), "./results/avg_temperature.txt")


def temp_range(df):
   
    months = [
        "December",
        "January",
        "February",
        "March",
        "April",
        "May",
        "June",
        "July",
        "August",
        "September",
        "October",
        "November",
    ]

   
    df["max_temp"] = df[months].max(axis=1)  # .max() for row calculation of the max
    df["min_temp"] = df[months].min(axis=1)
    df["temp_range"] = df["max_temp"] - df["min_temp"]
    largest_range = df["temp_range"].max()

    result = df.loc[
        df["temp_range"] == largest_range,
        ["STATION_NAME", "temp_range", "max_temp", "min_temp"],
    ]
    create_file(str(result), "./results/temp_range.txt")


def temp_stability(df):
    
    months = [
        "December",
        "January",
        "February",
        "March",
        "April",
        "May",
        "June",
        "July",
        "August",
        "September",
        "October",
        "November",
    ]

   
    df["temp_deviation"] = df[months].std(axis=1)

    min_std = df["temp_deviation"].min()
    stable_station = df[df["temp_deviation"] == min_std]["STATION_NAME"]
    stable_list = stable_station.tolist()
    max_std = df["temp_deviation"].max()
    var_station = df[df["temp_deviation"] == max_std]["STATION_NAME"]
    var_list = var_station.tolist()

    result = {
        "Most Stable": {station: {"std": float(min_std)} for station in stable_list},
        "Variable": {station: {"std": float(max_std)} for station in var_list},
    }
    create_file(str(result), "./results/temperature_stability.txt")


if __name__ == "__main__":
    path = "temperatures"
    all_files = glob.glob(os.path.join(path, "*.csv"))
    print(all_files)
    df = []
    for index, file in enumerate(all_files):
        data = pd.read_csv(file)
        file_row = data.shape[0]
        
        df.append(data)
    actual_df = pd.concat(df, ignore_index=True)

    
    sessional_avg = ses_avg(actual_df)
    temperature_range = temp_range(actual_df)
    temp_stability = temp_stability(actual_df)
