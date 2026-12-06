/t9c_(support|finance)@t9c_lab (LOG:.*AUDIT: SESSION|STATEMENT:)/ {
    line = tolower($0)
    role = $5
    sub(/@t9c_lab$/, "", role)

    if (line ~ /select payment_total from (public\.)?orders where /) {
        if (role == "t9c_support")
            print "ALARM | support | payment_total"
        else
            print "OK    | finance | payment_total"
    } else if (line ~ /select (order_id, )?status from (public\.)?orders where /) {
        print "OK    | " role " | status"
    } else {
        print "PAPERCAKTUAR | " role
    }
}
