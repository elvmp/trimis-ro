# Publishing @trimis/trimis-node to npm

## Step 1: Create npm Access Token

1. Go to: https://www.npmjs.com/settings/[your-username]/tokens
2. Click "Generate New Token"
3. Select token type: **"Automation"** (for CI/CD) or **"Publish"** (for manual publishing)
4. Copy the token immediately (you won't see it again!)

## Step 2: Login with Token

```bash
cd /var/www/trimis.ro/sdk/nodejs

# Method 1: Use .npmrc file (recommended)
echo "//registry.npmjs.org/:_authToken=YOUR_TOKEN_HERE" > ~/.npmrc
chmod 600 ~/.npmrc

# Method 2: Or login interactively
npm login --auth-type=legacy
# Username: [your-username]
# Password: [paste your token here]
# Email: [your-email]
```

## Step 3: Publish

```bash
npm publish --access public
```

## Alternative: Enable 2FA

If you prefer 2FA instead:

1. Go to: https://www.npmjs.com/settings/[your-username]/profile
2. Enable "Two-Factor Authentication"
3. Use Google Authenticator or Authy
4. Then run: `npm login` (will ask for 2FA code)
5. Then: `npm publish --access public`

## Verify Publication

After publishing, verify at:
- https://www.npmjs.com/package/@trimis/trimis-node

Users can then install with:
```bash
npm install @trimis/trimis-node
```
