import streamlit as st

import base64

def set_background(image_file):
    with open(image_file, "rb") as f:
        encoded = base64.b64encode(f.read()).decode()

    st.markdown(
        f"""
        <style>
        .stApp {{
            background-image: url("data:image/png;base64,{encoded}");
            background-size: cover;
            background-position: center;
        }}

        .stApp::before {{
            content: "";
            position: fixed;
            inset: 0;
            background: rgba(0, 0, 0, 0.45);
            z-index: -1;
        }}
        </style>
        """,
        unsafe_allow_html=True
    )
set_background("images/4.png")

st.markdown(
    """
    <style>
    /* Подложка под ВЕСЬ контент */
    .block-container {
        background: rgba(0, 0, 0, 0.6);
        padding: 40px;
        border-radius: 25px;
        margin-top: 30px;
    }

    /* Белый текст */
    h1, h2, h3, h4, h5, h6, p, span, li, div {
        color: white !important;
    }
    </style>
    """,
    unsafe_allow_html=True
)


col1, col2, col3 = st.columns([1, 3, 1])

with col1:
    st.image("images/1.png", width=220)

with col2:
    st.markdown(
        "<h1 style='text-align: center;'>Dr. VR46 Valentino Rossi and his champions MotoGP Bikes</h1>",
        unsafe_allow_html=True
    )

with col3:
    st.image("images/5.png", width=220)
st.write("Interactive gallery of MotoGP bikes used by Valentino Rossi ")

motorcycles = [
    {
        "name": "Aprilia RS125",
        "years": "1994-1997",
        "manufacturer": "Aprilia RS125",
        "image": "images/1997.jpg",
        "short_description": "It was his first title—and on a yellow engine, a harbinger of Rossi's future connection with the big time.\nHe became the second-youngest world champion in the 125cc class, riding an Aprilia for the Nastro Azzurro team.",
        "details": "Engine: 125cc two-stroke V4\nChampionships: 1997\nLivery: Classic Aprilia factory livery, often in vibrant yellow and black or yellow and red, with the sponsor's logo.\nStyle: An early, simpler racing design, reflecting Aprilia's subsidized GP series colors.\nPower: Maximum 24.8 kW (34 hp) at 11,000 rpm.\nTorque: Maximum 25 Nm at 9,000 rpm.\nTransmission: 6-speed, chain final drive.\nFront Suspension: Inverted forks with a 40 mm diameter stay, 120 mm of axle travel.\nRear Suspension: Swingarm with monoshock, 120 mm of axle travel.\nBrakes: Front brake - 320 mm diameter disc, 4-piston radial caliper; Rear brake - 220 mm diameter disc, 2-piston caliper.\nWheels: Front tire - 110/70-17, Rear - 150/60-17.\nWeight: dry weight - 115 kg, wet weight - 142 kg.\nFuel tank capacity: 11.5 l.\nKnown for brutal power and aggressive riding style."
    },
    {
        "name": "Aprilia RS250",
        "years": "1998-1999",
        "manufacturer": "Aprilia",
        "image": "images/1999.jpg",
        "short_description": "A second attempt in 2001 brought Valentino his first title in the class, with nine victories!",
        "details": "Engine: 990cc four-stroke\nChampionships: 1999\nLivery: Factory Aprilia – original corporate colors (black/red/yellow).\nDistinctive feature: The motorcycle was highly recognizable for its bold RS250 design and was the first to widely use the vibrant color scheme later associated with Rossi.\nPower: ~185 hp @ 11,500 rpm\nTorque: ~120 Nm @ ~9,500 rpm\nTransmission: 6-speed manual\nFront Suspension: Showa inverted telescopic forks, adjustable for compression and rebound damping\nRear Suspension: Showa Pro-Link monoshock with adjustable preload and damping\nBrake System:\nFront: Dual 310 mm discs, Nissin 4-piston calipers\nRear: Single 220 mm disc, Nissin 2-piston calipers\nWheels/Tires:\nFront tire: Michelin (size ~120/70-ZR17)\nRear tire: Michelin (~190/55-ZR17)\nDry weight: ~130 kg\nCapacity Fuel tank capacity: 24 liters\nNote: In 1999, the 500cc class with two-stroke engines was still in effect. The NSR500 was a liquid-cooled V4.\nFamous for smooth handling."
    },
    {
        "name": "Honda NSR500",
        "years": "2000–2001",
        "manufacturer": "Yamaha",
        "image": "images/2001.jpg",
        "short_description": "A second attempt in 2001 brought Valentino his first title in the class, with nine victories!",
        "details": "Engine: 990cc four-stroke\nChampionships: 2001\nLivery: Nastro Azzurro Honda – white and blue scheme with sponsor logos and bright accents.\nDetail: This was Rossi's last historic two-stroke championship bike.\nTorque: ~120 Nm @ ~9,500 rpm\n Transmission: 6-speed manual\n Front Suspension: Showa inverted telescopic forks, adjustable for compression \n and rebound damping\n Rear Suspension: Showa Pro-Link monoshock with adjustable preload and damping\n Brake System: \nFront: Dual 310 mm discs, Nissin 4-piston calipers\nRear: Single 220 mm disc, Nissin 2-piston calipers\n Wheels/Tires:\n Front tire: Michelin (size ~120/70-ZR17)\n Rear tire: Michelin (~190/55-ZR17)\n Dry weight: ~130 kg\n Fuel tank capacity: 24 liters\n Note: The 2001 season was the final year of the 500cc two-stroke era. Rossi won \n his first premier-class title aboard the iconic V4 NSR500, famed for its explosive \n power delivery and razor-sharp handling.\nFamous for smooth handling."
    },
    {
        "name": "Honda RC211V v.1 Livery 2002",
        "years": "2002–2003",
        "manufacturer": "Honda",
        "image": "images/2002.jpg",
        "short_description": "2002 was the debut year of the four-stroke Honda RC211V, replacing the two-stroke Honda NSR500. With 11 race wins, Rossi secured his second title, beating his closest rival (Max Biaggi) by more than a hundred points.",
        "details": "Engine: 990cc four-stroke\nChampionships: 2002\nLivery: Factory Repsol Honda – orange and white with Repsol branding, number 46.\nHighlights: 2002 was classic Repsol style.\nTorque: ~115–120 Nm @ ~10,000 rpm\nTransmission: 6-speed manual with pneumatic quick-shifter (from 2004)\nFront Suspension: Öhlins inverted forks, fully adjustable\nRear Suspension: Öhlins monoshock with progressive linkage and electronic damping control (by 2005)\nBrake System:\nFront: Dual 320 mm discs, Brembo radial-mount 4-piston calipers\nRear: Single 220 mm disc, Brembo 2-piston caliper\nWheels/Tires:\nFront tire: Michelin (~165/55-R17)\nRear tire: Michelin (~190/50-R17)\nDry weight: ~145 kg\nFuel tank capacity: 22 liters\nNote: The RC211V featured a unique 75.5° V5 four-stroke engine and dominated MotoGP from 2002 to 2005 with Rossi.\nRenowned for its balance of power, agility, and rider feedback.\nFamous for smooth handling."
    },
    {
        "name": "Honda RC211V v.2 Livery 2003",
        "years": "2002–2003",
        "manufacturer": "Honda",
        "image": "images/2003.jpg",
        "short_description": "Rossi defended his title on the RC211V – but then decided not to renew his contract with Honda and moved to Yamaha, where he would get to know the YZR-M1.",
        "details": "Engine: 990cc four-stroke\nChampionships: 2003\nLivery: Factory Repsol Honda – orange and white with Repsol branding, number 46.\nHighlights: 2002 was classic Repsol style.\n2003 included a special final scheme (competition design) at the last round in Valencia, which is now considered iconic.\nTorque: ~115–120 Nm @ ~10,000 rpm\nTransmission: 6-speed manual with pneumatic quick-shifter (from 2004)\nFront Suspension: Öhlins inverted forks, fully adjustable\nRear Suspension: Öhlins monoshock with progressive linkage and electronic damping control (by 2005)\nBrake System:\nFront: Dual 320 mm discs, Brembo radial-mount 4-piston calipers\nRear: Single 220 mm disc, Brembo 2-piston caliper\nWheels/Tires:\nFront tire: Michelin (~165/55-R17)\nRear tire: Michelin (~190/50-R17)\nDry weight: ~145 kg\nFuel tank capacity: 22 liters\nNote: The RC211V featured a unique 75.5° V5 four-stroke engine and dominated MotoGP from 2002 to 2005 with Rossi.\nRenowned for its balance of power, agility, and rider feedback.\nFamous for smooth handling."
    },
    {
        "name": "Yamaha YZR-M1 v.1 Livery 2004",
        "years": "2004–2010",
        "manufacturer": "Yamaha",
        "image": "images/2004.jpg",
        "short_description": "The bike that shocked MotoGP when Rossi won with Yamaha. the beginning of the great era of Rossi with the blue motor ",
        "details": "Engine: 990cc four-stroke\nChampionships: 2004\n2004 Livery: Gauloises Fortuna Yamaha – dark blue with yellow accents.\nTorque: ~105–110 Nm @ ~12,000 rpm\nTransmission: 6-speed manual with pneumatic shift actuator\nFront Suspension: Öhlins inverted forks with electronic semi-active damping (by 2009)\nRear Suspension: Öhlins monoshock with rising-rate linkage and electronic adjustment\nBrake System:\nFront: Dual 320 mm discs, Brembo monobloc radial 4-piston calipers\nRear: Single 220 mm disc, Brembo 2-piston caliper\nWheels/Tires:\nFront tire: Bridgestone (~165/70-R16.5)\nRear tire: Bridgestone (~190/55-R16.5)\nDry weight: ~148 kg\nFuel tank capacity: 21 liters\nNote: From 2008, Bridgestone became the sole tire supplier in MotoGP. The 800cc YZR-M1 was key to Rossi’s 2008 championship.\nKnown for exceptional cornering speed and precise chassis feedback.\nFamous for smooth handling."
    },
    {
        "name": "Yamaha YZR-M1 v.2 Livery 2005",
        "years": "2004–2010",
        "manufacturer": "Yamaha",
        "image": "images/2005.jpg",
        "short_description": "In 2005, the YZR-M1 and Valentino Rossi duo once again emerged as the strongest.",
        "details": "Engine: 990cc four-stroke\nChampionships: 2005\n2005 Livery: Gauloises Yamaha Team – similar basic scheme (blue/yellow), but with sponsor variations. \n2005 Special Liveries: In honor of Yamaha's 50th anniversary – a retro Speed Block style with yellow and white variations at select events.\nTorque: ~105–110 Nm @ ~12,000 rpm\nTransmission: 6-speed manual with pneumatic shift actuator\nFront Suspension: Öhlins inverted forks with electronic semi-active damping (by 2009)\nRear Suspension: Öhlins monoshock with rising-rate linkage and electronic adjustment\nBrake System:\nFront: Dual 320 mm discs, Brembo monobloc radial 4-piston calipers\nRear: Single 220 mm disc, Brembo 2-piston caliper\nWheels/Tires:\nFront tire: Bridgestone (~165/70-R16.5)\nRear tire: Bridgestone (~190/55-R16.5)\nDry weight: ~148 kg\nFuel tank capacity: 21 liters\nNote: From 2008, Bridgestone became the sole tire supplier in MotoGP. The 800cc YZR-M1 was key to Rossi’s 2008 championship.\nKnown for exceptional cornering speed and precise chassis feedback.\nFamous for smooth handling."
    },
    {
        "name": "Yamaha YZR-M1 v.5 Livery 2008",
        "years": "2004–2010",
        "manufacturer": "Yamaha",
        "image": "images/2008.jpg",
        "short_description": "2008 saw many beautiful duels of victory and joy. Valentino won in both wet and dry conditions.",
        "details": "Engine: 990cc four-stroke\nChampionships: 2008\nLivery: Fiat Yamaha Team - a combination of Yamaha blue and red and white accents from sponsor Fiat.\nCharacter: Rossi in its mature form - a strong contrast between the blue base color and bright logos.\nTorque: ~105–110 Nm @ ~12,000 rpm\nTransmission: 6-speed manual with pneumatic shift actuator\nFront Suspension: Öhlins inverted forks with electronic semi-active damping (by 2009)\nRear Suspension: Öhlins monoshock with rising-rate linkage and electronic adjustment\nBrake System:\nFront: Dual 320 mm discs, Brembo monobloc radial 4-piston calipers\nRear: Single 220 mm disc, Brembo 2-piston caliper\nWheels/Tires:\nFront tire: Bridgestone (~165/70-R16.5)\nRear tire: Bridgestone (~190/55-R16.5)\nDry weight: ~148 kg\nFuel tank capacity: 21 liters\nNote: From 2008, Bridgestone became the sole tire supplier in MotoGP. The 800cc YZR-M1 was key to Rossi’s 2008 championship.\nKnown for exceptional cornering speed and precise chassis feedback.\nFamous for smooth handling."
    },    {
        "name": "Yamaha YZR-M1 v.6 Livery 2009",
        "years": "2004–2010",
        "manufacturer": "Yamaha",
        "image": "images/2009.jpg",
        "short_description": "Rossi was going for his seventh MotoGP title, the ninth of his career. The rest were trying to catch him…",
        "details": "Engine: 990cc four-stroke\nChampionships: 2009\nLivery: Continuation of the Fiat Yamaha Team – similar to the 2008 scheme, with slight updates to the logos and sponsor layout. \nMemorable style: bright corporate graphics, still easily recognizable among fans to this day.\nTorque: ~105–110 Nm @ ~12,000 rpm\nTransmission: 6-speed manual with pneumatic shift actuator\nFront Suspension: Öhlins inverted forks with electronic semi-active damping (by 2009)\nRear Suspension: Öhlins monoshock with rising-rate linkage and electronic adjustment\nBrake System:\nFront: Dual 320 mm discs, Brembo monobloc radial 4-piston calipers\nRear: Single 220 mm disc, Brembo 2-piston caliper\nWheels/Tires:\nFront tire: Bridgestone (~165/70-R16.5)\nRear tire: Bridgestone (~190/55-R16.5)\nDry weight: ~148 kg\nFuel tank capacity: 21 liters\nNote: From 2008, Bridgestone became the sole tire supplier in MotoGP. The 800cc YZR-M1 was key to Rossi’s 2008 championship.\nKnown for exceptional cornering speed and precise chassis feedback.\nFamous for smooth handling."
    }
]

if "selected_bike" not in st.session_state:
    st.session_state.selected_bike = None

# main page or details page
if st.session_state.selected_bike is None:
    st.subheader("🏁 Here are 9 motorcycles with which the Doctor took his titles in 3 different categories of circuit road racing 🏍️🏍️")

    for bike in motorcycles:
        st.subheader(bike["name"])
        st.image(bike["image"], width=600)
        st.write(bike["short_description"])

        if st.button(f"View details: {bike['name']}"):
            st.session_state.selected_bike = bike

        st.divider()

else:
    bike = st.session_state.selected_bike

    st.header(bike["name"])
    st.image(bike["image"], width=400)

    st.markdown(f"**Manufacturer:** {bike['manufacturer']}")
    st.markdown(f"**Years:** {bike['years']}")

    st.subheader("Details")
    st.text(bike["details"])



    if st.button("⬅ Back to all bikes"):
        st.session_state.selected_bike = None





