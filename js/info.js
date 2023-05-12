var profileData = {};
try {
  var hairColor = document.querySelector('li[title="hair color"]');
  profileData['hair'] = hairColor.nextElementSibling.textContent.trim();
} catch (e) {
  profileData['hair'] = 'none';
}
try {
  var eyeColor = document.querySelector('li[title="eye color"]');
  profileData['eyes'] = eyeColor.nextElementSibling.textContent.trim();
} catch (e) {
  profileData['eyes'] = 'none';
}
try {
  var skinColor = document.querySelector('li[title="skin color"]');
  profileData['skin'] = skinColor.nextElementSibling.textContent.trim();
} catch (e) {
  profileData['skin'] = 'none';
}
try {
  var joinDate = document.querySelector('#account_profile_join_date').textContent.trim();
  profileData['join_date'] = joinDate ;
} catch (e) {
  profileData['join_date'] = 'none';
}
 return profileData;
