import requests
from typing import Dict, List, Optional, Any


class TrimisClient:
    """Official Trimis SDK for Python"""
    
    def __init__(self, api_key: str, base_url: str = "https://trimis.ro", timeout: int = 10):
        self.api_key = api_key
        self.base_url = base_url
        self.timeout = timeout
        self.headers = {
            "Authorization": f"Bearer {api_key}",
            "Content-Type": "application/json"
        }
    
    def _request(self, method: str, endpoint: str, data: Optional[Dict] = None) -> Dict:
        """Make HTTP request to Trimis API"""
        url = f"{self.base_url}{endpoint}"
        
        try:
            if method == "GET":
                response = requests.get(url, headers=self.headers, timeout=self.timeout, params=data)
            elif method == "POST":
                response = requests.post(url, headers=self.headers, json=data, timeout=self.timeout)
            elif method == "DELETE":
                response = requests.delete(url, headers=self.headers, timeout=self.timeout, params=data)
            else:
                raise ValueError(f"Unsupported method: {method}")
            
            response.raise_for_status()
            return {"success": True, "data": response.json()}
        except requests.exceptions.HTTPError as e:
            error_data = e.response.json() if e.response.content else {}
            return {
                "success": False,
                "error": error_data.get("error", str(e)),
                "status": e.response.status_code
            }
        except requests.exceptions.RequestException as e:
            return {"success": False, "error": str(e)}
    
    # Email API
    def send_email(self, to: str, from_email: str, subject: str, 
                   html: Optional[str] = None, text: Optional[str] = None,
                   track_opens: bool = True, track_clicks: bool = True) -> Dict:
        """Send an email"""
        data = {
            "to": to,
            "from": from_email,
            "subject": subject,
            "track_opens": track_opens,
            "track_clicks": track_clicks
        }
        if html:
            data["html"] = html
        if text:
            data["text"] = text
        
        return self._request("POST", "/api/send.php", data)
    
    # Notification Hub API
    def send_notification(self, to: str, from_email: str, template: str,
                         variables: Optional[Dict] = None, channel: str = "email") -> Dict:
        """Send notification using template"""
        data = {
            "to": to,
            "from": from_email,
            "template": template,
            "variables": variables or {},
            "channel": channel
        }
        return self._request("POST", "/api/v1/notifications/send", data)
    
    def get_notification(self, notification_id: str) -> Dict:
        """Get notification status"""
        return self._request("GET", f"/api/v1/notifications/{notification_id}")
    
    # Push Notifications API
    def get_vapid_key(self) -> Dict:
        """Get VAPID public key for web push"""
        return self._request("GET", "/api/v1/push/vapid-key")
    
    def subscribe_push(self, user_id: str, platform: str, **kwargs) -> Dict:
        """Subscribe user to push notifications"""
        data = {
            "user_id": user_id,
            "platform": platform
        }
        if platform == "web" and "subscription" in kwargs:
            data["subscription"] = kwargs["subscription"]
        elif platform == "android" and "fcm_token" in kwargs:
            data["fcm_token"] = kwargs["fcm_token"]
        elif platform == "ios" and "apns_token" in kwargs:
            data["apns_token"] = kwargs["apns_token"]
        
        return self._request("POST", "/api/v1/push/subscribe", data)
    
    def send_push(self, user_ids: List[str], title: str, body: str,
                  url: Optional[str] = None, icon: Optional[str] = None) -> Dict:
        """Send push notification"""
        data = {
            "user_ids": user_ids,
            "title": title,
            "body": body
        }
        if url:
            data["url"] = url
        if icon:
            data["icon"] = icon
        
        return self._request("POST", "/api/v1/push/send", data)
    
    # Chat API
    def create_conversation(self, conversation_type: str = "direct",
                           participants: Optional[List[Dict]] = None,
                           name: Optional[str] = None) -> Dict:
        """Create a chat conversation"""
        data = {
            "type": conversation_type,
            "participants": participants or []
        }
        if name:
            data["name"] = name
        
        return self._request("POST", "/api/v1/chat/conversations", data)
    
    def send_message(self, conversation_id: str, sender_id: str, content: str,
                    content_type: str = "text") -> Dict:
        """Send a chat message"""
        data = {
            "sender_id": sender_id,
            "content": content,
            "content_type": content_type
        }
        return self._request("POST", f"/api/v1/chat/conversations/{conversation_id}/messages", data)
    
    def get_messages(self, conversation_id: str, limit: int = 50) -> Dict:
        """Get messages from a conversation"""
        return self._request("GET", f"/api/v1/chat/conversations/{conversation_id}/messages", {"limit": limit})
    
    def mark_message_read(self, message_id: str, user_id: str) -> Dict:
        """Mark a message as read"""
        return self._request("POST", f"/api/v1/chat/messages/{message_id}/read", {"user_id": user_id})


# Convenience aliases
Trimis = TrimisClient
