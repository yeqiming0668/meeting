import logging
import numpy as np
from PIL import Image
from scipy.stats import pearsonr, spearmanr, kendalltau

# 自定义异常类
class ImageQueryError(Exception):
    pass

class ImageQueryShapeNotMatchError(ImageQueryError):
    def __init__(self, shape1, shape2):
        self.shape1 = shape1
        self.shape2 = shape2
        super().__init__(f"Image shapes not match: {self.shape1} vs. {self.shape2}")

class ImageQuery:
    def __init__(self, img_path):
        self.img_path = img_path

    # 异常捕获和处理
    def _create_image(self):
        try:
            img = Image.open(self.img_path)
        except FileNotFoundError as e:
            logging.error(f"Failed to open image {self.img_path}: {e}")
            return None
        except PIL.UnidentifiedImageError as e:
            logging.error(f"Failed to identify image {self.img_path}: {e}")
            return None
        else:
            return img

    # 自定义异常抛出
    def pixel_difference(self, other_img):
        img1 = self._create_image()
        img2 = other_img._create_image()

        if img1 is None or img2 is None:
            return None

        # 比较图片形状
        if img1.size != img2.size:
            raise ImageQueryShapeNotMatchError(img1.size, img2.size)

        # 计算相似性
        diff = np.array(img1) - np.array(img2)
        sum_diff = np.sum(np.abs(diff))
        pixel_count = img1.size[0] * img1.size[1]
        similarity = 1 - (sum_diff / pixel_count)
        return similarity

    def pearson_correlation(self, other_img):
        img1 = self._create_image()
        img2 = other_img._create_image()

        # 直方图统计
        hist1 = img1.histogram()
        hist2 = img2.histogram()

        # 计算Pearson相关性
        corr, pval = pearsonr(hist1, hist2)
        return corr, pval

    def spearman_correlation(self, other_img):
        img1 = self._create_image()
        img2 = other_img._create_image()

        # 直方图统计
        hist1 = img1.histogram()
        hist2 = img2.histogram()

        # 计算Spearman相关性
        corr, pval = spearmanr(hist1, hist2)
        return corr, pval

    def kendall_correlation(self, other_img):
        img1 = self._create_image()
        img2 = other_img._create_image()

        # 直方图统计
        hist1 = img1.histogram()
        hist2 = img2.histogram()

        # 计算Kendall相关性
        corr, pval = kendalltau(hist1, hist2)
        return corr, pval

