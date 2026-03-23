import re

file_path = '/Users/tugrulfirat/designs/plaza-centre-ville/index4.html'
with open(file_path, 'r', encoding='utf-8') as f:
    html = f.read()

# 1. Inject Global Intro
global_intro_html = """
    <!-- Global Intro (Restored from original site) -->
    <section class="max-w-[1000px] mx-auto px-6 py-20 text-center">
        <p class="text-xl md:text-3xl font-light leading-relaxed text-gray-800">
            “Embrace the allure of Plaza Centre-Ville, situated in the heart of vibrant downtown Montreal. With a blend of city chic, timeless elegance, and rustic charm, our ballroom and banquet hall provide the perfect backdrop for plenty of occasions.”
        </p>
    </section>
"""
# Insert right before the Toggle Section (which has ID btn-corporate)
html = html.replace('<!-- 2. The Experience Toggle (Massive Headers) -->', global_intro_html + '\n    <!-- 2. The Experience Toggle (Massive Headers) -->')

# 2. Inject Corporate Amenities
corporate_amenities_html = """
                            <!-- Corporate Amenities Restored -->
                            <div class="mt-8 border-t border-gray-200 pt-6">
                                <h4 class="text-[10px] uppercase tracking-widest font-bold text-gray-400 mb-4">Corporate Amenities</h4>
                                <ul class="grid grid-cols-2 gap-y-3 text-xs font-semibold text-gray-700">
                                    <li>Audiovisual equipment</li>
                                    <li>Breakout rooms</li>
                                    <li>Executive lounge</li>
                                    <li>Meeting rooms</li>
                                    <li>Lounge area</li>
                                    <li>Turn-key packages</li>
                                    <li>Hotel/airport proximity</li>
                                    <li>Wheelchair access</li>
                                </ul>
                            </div>
"""
# Insert after "View Configurations" button in Corporate View
html = html.replace('<a href="#" class="btn-outline">View Configurations</a>\n                            </div>', '<a href="#" class="btn-outline">View Configurations</a>\n                            </div>' + corporate_amenities_html)

# 3. Inject Social Amenities
social_amenities_html = """
                            <!-- Social Amenities Restored -->
                            <div class="mt-8 border-t border-gray-200 pt-6">
                                <h4 class="text-[10px] uppercase tracking-widest font-bold text-[#B58C6B] mb-4">Social & Wedding Amenities</h4>
                                <ul class="grid grid-cols-2 gap-y-3 text-xs font-semibold text-gray-700">
                                    <li>Ceremony Space</li>
                                    <li>Bridal suite</li>
                                    <li>Wedding/Event coordinator</li>
                                    <li>Centerpieces and linens</li>
                                    <li>Cocktail area</li>
                                    <li>Nearby photoshoot locations</li>
                                    <li>Bar beverage services</li>
                                    <li>Wheelchair access</li>
                                </ul>
                            </div>
"""
# Insert after "Inquire for Dates" button in Social View
html = html.replace('<a href="#" class="btn-outline">Inquire for Dates</a>\n                            </div>', '<a href="#" class="btn-outline">Inquire for Dates</a>\n                            </div>' + social_amenities_html)

# 4. Expand Dining Options
expanded_dining_html = """
            <!-- 6. Popular Destinations Layout -> Dining Formats (Expanded to 6 options) -->
            <section class="max-w-[1400px] mx-auto px-6 py-24 mb-12 border-t border-gray-200">
                <h2 class="text-3xl h-bold mb-12">Dining Experience</h2>
                <div class="grid grid-cols-1 md:grid-cols-3 gap-x-6 gap-y-12">
                    <div class="group cursor-pointer">
                        <div class="aspect-[3/4] overflow-hidden mb-4 relative">
                            <img src="images/DSC05356_resize_42bf47b0f9fbd735616adfa1279cce1a.jpg" class="w-full h-full object-cover transition duration-700 group-hover:scale-105">
                        </div>
                        <h4 class="font-bold text-lg">Plated Service</h4>
                        <p class="text-sm text-gray-600 mt-2">Savor elegance with meticulously crafted meals, artfully presented to delight the senses and elevate your celebration.</p>
                    </div>
                    <div class="group cursor-pointer">
                        <div class="aspect-[3/4] overflow-hidden mb-4 relative bg-gray-100">
                            <img src="images/DSC05366_resize_42bf47b0f9fbd735616adfa1279cce1a.jpg" class="w-full h-full object-cover transition duration-700 group-hover:scale-105">
                        </div>
                        <h4 class="font-bold text-lg">Interactive Food Stations</h4>
                        <p class="text-sm text-gray-600 mt-2">Personalize your dining experience with a variety of small delights, adding a personalized touch to your celebration.</p>
                    </div>
                    <div class="group cursor-pointer">
                        <div class="aspect-[3/4] overflow-hidden mb-4 relative bg-gray-100">
                             <img src="images/DSC05368_resize_42bf47b0f9fbd735616adfa1279cce1a.jpg" class="w-full h-full object-cover transition duration-700 group-hover:scale-105">
                        </div>
                        <h4 class="font-bold text-lg">Buffet-style Dining</h4>
                        <p class="text-sm text-gray-600 mt-2">Delight in the abundance with a diverse array of dishes, allowing guests to indulge in their favorites.</p>
                    </div>
                    <div class="group cursor-pointer">
                        <h4 class="font-bold text-lg border-t border-gray-200 pt-4">Cocktail Reception</h4>
                        <p class="text-sm text-gray-600 mt-2">In a lively atmosphere, enjoy delicious cocktails and a selection of small bites throughout the evening.</p>
                    </div>
                    <div class="group cursor-pointer">
                        <h4 class="font-bold text-lg border-t border-gray-200 pt-4">Canapés</h4>
                        <p class="text-sm text-gray-600 mt-2">The perfect prelude, our canapés offer a moment of indulgence and anticipation, ensuring that the festivities start on a high note.</p>
                    </div>
                    <div class="group cursor-pointer">
                        <h4 class="font-bold text-lg border-t border-gray-200 pt-4">Family-style Service</h4>
                        <p class="text-sm text-gray-600 mt-2">This communal feast allows guests to bond over the joy of food, making the meal a cherished moment.</p>
                    </div>
                </div>
            </section>
"""

# Replace the existing dining section in the social view
html = re.sub(r'<!-- 6. Popular Destinations Layout -> Dining Formats.*?</section>', expanded_dining_html, html, flags=re.DOTALL)

with open(file_path, 'w', encoding='utf-8') as f:
    f.write(html)

print("Successfully injected missing content into index4.html")
