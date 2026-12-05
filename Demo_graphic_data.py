
import pandas as pd

def calculate_demographic_data(print_data=True):

    df = pd.read_csv('adult.data.csv')

    race_count = df['race'].value_counts()

    average_age_men = round(df[df['sex'] == 'Male']['age'].mean(), 1)

    percentage_bachelors = round(
        (df['education'] == 'Bachelors').mean() * 100, 1
    )

    higher_education = df[
        df['education'].isin(['Bachelors', 'Masters', 'Doctorate'])
    ]

    lower_education = df[
        ~df['education'].isin(['Bachelors', 'Masters', 'Doctorate'])
    ]

    higher_education_rich = round(
        (higher_education['salary'] == '>50K').mean() * 100, 1
    )

    lower_education_rich = round(
        (lower_education['salary'] == '>50K').mean() * 100, 1
    )

    min_work_hours = df['hours-per-week'].min()

    num_min_workers = df[
        df['hours-per-week'] == min_work_hours
    ]

    rich_percentage = round(
        (num_min_workers['salary'] == '>50K').mean() * 100, 1
    )

    country_percentage = df.groupby('native-country')['salary'].apply(
        lambda x: (x == '>50K').mean() * 100
    )

    highest_earning_country = country_percentage.idxmax()

    highest_earning_country_percentage = round(
        country_percentage.max(), 1
    )

    top_IN_occupation = df[
        (df['native-country'] == 'India') &
        (df['salary'] == '>50K')
    ]['occupation'].value_counts().idxmax()

    if print_data:
        print("Number of people of each race:")
        print(race_count)

        print("Average age of men:", average_age_men)

        print("Percentage with Bachelor's degree:", percentage_bachelors)

        print("Percentage with higher education earning >50K:",
              higher_education_rich)

        print("Percentage without higher education earning >50K:",
              lower_education_rich)

        print("Minimum work hours:", min_work_hours)

        print("Percentage of minimum-hour workers earning >50K:",
              rich_percentage)

        print("Country with highest percentage earning >50K:",
              highest_earning_country)

        print("Percentage of people earning >50K in that country:",
              highest_earning_country_percentage)

        print("Top occupation in India earning >50K:",
              top_IN_occupation)

    return {
        'race_count': race_count,
        'average_age_men': average_age_men,
        'percentage_bachelors': percentage_bachelors,
        'higher_education_rich': higher_education_rich,
        'lower_education_rich': lower_education_rich,
        'min_work_hours': min_work_hours,
        'rich_percentage': rich_percentage,
        'highest_earning_country': highest_earning_country,
        'highest_earning_country_percentage': highest_earning_country_percentage,
        'top_IN_occupation': top_IN_occupation
    }
