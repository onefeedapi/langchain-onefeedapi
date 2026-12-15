import unittest
from unittest.mock import patch
from langchain_onefeedapi import approved_page, describe_social_api


class Tests(unittest.TestCase):
    @patch('onefeedapi._get')
    def test_lookup(self, get):
        get.return_value = {'data': {'capabilities': [{'id':'douyin.trends.list','pricing':{'price':'0.02','max_charge':'0.02'}}]}}
        self.assertEqual(describe_social_api.invoke({'capability':'douyin.trends.list'})['price'],'0.02')
        self.assertIn('error', describe_social_api.invoke({'capability':'unknown'}))
        self.assertFalse(get.call_args.args[0].has_header('Authorization'))

    @patch.dict('os.environ', ONEFEED_API_KEY='test-only')
    @patch('onefeedapi._get')
    def test_page(self, get):
        params = {'keyword':'sample'}
        get.return_value = {'data': [1]}
        t = approved_page('douyin.videos.search',params,max_price='0.02',request_id='sample-request-01')
        params.clear()
        self.assertEqual(t.invoke({}),get.return_value)
        req = get.call_args.args[0]
        self.assertTrue(req.full_url.endswith('/douyin/videos/search?keyword=sample'))
        self.assertEqual(req.get_header('X-max-price'),'0.02')
        self.assertEqual(req.get_header('Idempotency-key'),'sample-request-01')
        with self.assertRaises(RuntimeError):
            t.invoke({})
        get.assert_called_once()

    def test_limits(self):
        for price in ['0','-1','NaN','1e8']:
            with self.assertRaises(ValueError):
                approved_page('douyin.trends.list',{},max_price=price,request_id='sample-request-02')

    @patch.dict('os.environ', clear=True)
    def test_missing_key(self):
        t=approved_page('douyin.trends.list',{},max_price='0.02',request_id='sample-request-03')
        with self.assertRaises(ValueError):
            t.invoke({})
        with self.assertRaises(RuntimeError):
            t.invoke({})
