from flask import Flask, render_template, request, redirect, url_for
import cylinder
import sphere

app = Flask(__name__)

# Flask route for the index aka 'home' page
# uses html template for user selection
@app.route("/", methods = ["GET", "POST"])
def mainForm():
    if request.method == "POST":
        # Log exactly what is coming from the form to your terminal
        print(f"Form Data: {request.form}") 
        
        sphere_choice = request.form.get("sphere")
        cylinder_choice = request.form.get("cylinder")
        
        # Check if the keys exist in the form data at all
        if "sphere" in request.form:
            return redirect(url_for('sphereForm'))
        elif "cylinder" in request.form:
            return redirect(url_for('cylinderForm'))
            
    return render_template("index.html")
# Flask route for the cylinder calculations page
@app.route("/cylinder", methods = ["GET", "POST"])
def cylinderForm():
    if request.method == "POST":
        radius = request.form.get("rad")
        height = request.form.get("hgt")
        # Ensure values are converted to float for calculation
        vol = cylinder.volume(float(radius), float(height))
        return render_template("cylinder.html", radius=radius, height=height, volume=vol)
    
    return render_template("cylinder.html")

# Flask route for the sphere calculations page
@app.route("/sphere", methods = ["GET", "POST"])
@app.route("/sphere", methods = ["GET", "POST"])
def sphereForm():
    if request.method == "POST":
        # Getting input with name = rad from the sphere.html form
        radius = request.form.get("rad") 
        
        # Calculate volume using your sphere.py module
        vol = sphere.calculateVolume(float(radius)) 
        
        # Return results to the template
        return render_template("sphere.html", radius=radius, volume=vol)
    
    return render_template("sphere.html")
    
if __name__ == "__main__":
    app.run(debug=True)