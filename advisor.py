def get_advice(crop, temp, humidity):

    score = (temp * 0.6) + (humidity * 0.4)

    if crop == "rice":
        if score > 60:
            return "✅ Excellent conditions for rice cultivation"
        else:
            return "⚠️ Moderate conditions for rice"

    elif crop == "wheat":
        if 40 < score < 70:
            return "✅ Good conditions for wheat cultivation"
        else:
            return "⚠️ Not suitable for wheat right now"

    elif crop == "corn":
        if score > 50:
            return "✅ Corn can be planted"
        else:
            return "⚠️ Conditions are not ideal for corn"

    else:
        return "ℹ️ No advice available for this crop"