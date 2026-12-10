import Kenya.Constitution

/-!
# The First Schedule: the counties

Article 6(1) divides Kenya into the counties in the First Schedule. The list is
transcribed here name for name; the theorem checks that it has forty-seven
entries, one per county delegation in the Senate, and that no name repeats.
`Kenya.Source` pins the whole list to the text.

What is not modelled: the boundaries themselves.
-/

namespace Kenya

/-- The First Schedule, in the order printed there. -/
def countyNames : List String :=
  ["Mombasa", "Kwale", "Kilifi", "Tana River", "Lamu", "Taita/Taveta",
   "Garissa", "Wajir", "Mandera", "Marsabit", "Isiolo", "Meru",
   "Tharaka-Nithi", "Embu", "Kitui", "Machakos", "Makueni",
   "Nyandarua", "Nyeri", "Kirinyaga", "Murang'a", "Kiambu",
   "Turkana", "West Pokot", "Samburu", "Trans Nzoia",
   "Uasin Gishu", "Elgeyo/Marakwet", "Nandi", "Baringo",
   "Laikipia", "Nakuru", "Narok", "Kajiado", "Kericho",
   "Bomet", "Kakamega", "Vihiga", "Bungoma", "Busia",
   "Siaya", "Kisumu", "Homa Bay", "Migori", "Kisii",
   "Nyamira", "Nairobi City"]

theorem forty_seven_counties : countyNames.length = 47 := by decide

theorem one_county_one_delegation : countyNames.length = countyDelegations := by
  decide

theorem no_county_is_listed_twice : countyNames.eraseDups.length = 47 := by
  decide

theorem the_first_and_last : countyNames.head? = some "Mombasa" ∧
    countyNames.getLast? = some "Nairobi City" := by decide

#eval s!"First Schedule: {countyNames.length} counties, from {countyNames.head?} to {countyNames.getLast?}"

end Kenya
