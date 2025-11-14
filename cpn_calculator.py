# student SSC marks
obtained_ssc_marks = int(input("Enter your obtain SSC marks "))
total_ssc_marks = int(input("Enter total SSC marks "))
# total ssc perc
ssc_perc = (obtained_ssc_marks / total_ssc_marks) * 100
# 10% of ssc marks
ssc_10_perc = round((ssc_perc / 100) * 10, 3)

# student HSC marks
obtained_hsc_marks = int(input("Enter your obtain HSC marks "))
total_hsc_marks = int(input("Enter total HSC marks "))
# total HSC
hsc_perc = (obtained_hsc_marks / total_hsc_marks) * 100
# 30% of ssc marks
hsc_30_perc = round((ssc_perc / 100) * 30, 3)

# ECAT score
total_ecat_score = int(input("Enter total ECAT score "))
obtain_ecat_score = int(input("Enter your obtained ECAT score "))

# ECAT perecentage
ecat_perc = (obtain_ecat_score / total_ecat_score) * 100
ecat_60_perc = round(ecat_perc/100 * 60, 3)

# Calculated CPN
cpn = ssc_10_perc + hsc_30_perc + ecat_60_perc

# show cpn
print(cpn)

